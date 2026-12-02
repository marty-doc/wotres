# uilogging.advanced_achievement.logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.advanced_achievement.logger
- **Objects:** 63
- **Updated:** 2026-12-02 11:23:11

## Objects

### uilogging.advanced_achievement.logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/advanced_achievement/logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AdvancedAchievementActions", 
    "AdvancedAchievementEarningLogger", 
    "AdvancedAchievementInfoKeys", 
    "AdvancedAchievementKeys", 
    "AdvancedAchievementLogger", 
    "AdvancedAchievementMetricsLoger", 
    "AdvancedAchievementRewardLogger", 
    "AdvancedAchievementStates", 
    "AdvancedAchievementSubcategory", 
    "AdvancedAchievementViewKey", 
    "FEATURE", 
    "IAchievementsController", 
    "MetricsLogger", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "dependency", 
    "getAchievementByID", 
    "noexcept"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CLICK", 
    "DISPLAY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementActions"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "logNotificationClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger.logNotificationClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementInfoKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ANOTHER_PLAYER", 
    "MULTIPLE", 
    "PLAYER", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementInfoKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementInfoKeys"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACHIEVEMENT_CARD", 
    "ANOTHER_PLAYER", 
    "EARNING_NOTIFICATION", 
    "SUBCATEGORY", 
    "UPCOMING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementKeys"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AdvancedAchievementLogger__SUBCATEGORY", 
    "_AdvancedAchievementLogger__achievementsController", 
    "_AdvancedAchievementLogger__getStateInfo", 
    "_parentViewKey", 
    "logCardClick", 
    "logCategoryClick", 
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger._AdvancedAchievementLogger__getStateInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logCardClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logCategoryClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger.logClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_parentViewKey", 
    "logRewardClick"
  ], 
  "bases": [
    "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger.logRewardClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### uilogging.advanced_achievement.logger.AdvancedAchievementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETED", 
    "IN_PROGRESS", 
    "NO_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementStates"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementSubcategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "NATIONS", 
    "TROPHY", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementSubcategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementSubcategory"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CATALOG", 
    "EARNING", 
    "HANGAR", 
    "NOTIFICATION_CENTER", 
    "PLAYER_COLLECTION", 
    "REWARD_SCREEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### uilogging.advanced_achievement.logger.AdvancedAchievementViewKey._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementViewKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### uilogging.advanced_achievement.logger.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advanced_achievement

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onNewAchievementsEarned", 
    "onUnseenAchievementsUpdate", 
    "onUpdate", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getAchievementByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementID, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getTotalAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getTotalScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getTrophiesAchievements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getTrophiesAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.initUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.seeUnseenAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.IAchievementsController.setShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.MetricsLogger"
}

### uilogging.advanced_achievement.logger.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.advanced_achievement.logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.getAchievementByID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.advanced_achievement.logger.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- uilogging.advanced_achievement.logger.AdvancedAchievementInfoKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementInfoKeys - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementInfoKeys._member_type_ (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger.logClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger.onViewOpen (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementViewKey - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementViewKey - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementViewKey._member_type_ (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementKeys - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementKeys._member_type_ (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getProgress (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getShowHint (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.setShowHint (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getCurrentScore (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getTotalScore (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getAchievementByID (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementSubcategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementSubcategory - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementSubcategory._member_type_ (Runtime class dictionary)
- uilogging.advanced_achievement.logger.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.advanced_achievement.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.MetricsLogger.log (Runtime class dictionary)
- uilogging.advanced_achievement.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.advanced_achievement.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementStates - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementStates._member_type_ (Runtime class dictionary)
- uilogging.advanced_achievement.logger - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- uilogging.advanced_achievement.logger.AdvancedAchievementActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementActions - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementActions._member_type_ (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger - **INHERITS** -> uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementLogger._AdvancedAchievementLogger__getStateInfo (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logCardClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logCategoryClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementLogger.onViewOpen (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger - **INHERITS** -> uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger.logRewardClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger - **INHERITS** -> uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger.logNotificationClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger - **DECLARES_METHOD** -> uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger.onViewOpen (Runtime class dictionary)