# -*- coding: utf-8 -*-
"""Deterministic assistant/orchestrator foundation; no autonomous file writes."""
from __future__ import print_function
import os,json,time
try:
 from ..worker_dispatcher import dispatch
except (ImportError,ValueError):
 from worker_dispatcher import dispatch

RESOURCE_TYPES=(".model",".visual_processed",".primitives_processed",".obj",".mtl",".dds")
class EditorAssistantOrchestrator(object):
 def __init__(self,includes_dir=None):
  self.includes_dir=includes_dir
  self.history=[]
 def classify(self,path):
  low=path.lower()
  ext=os.path.splitext(low)[1]
  if ext==".json":
   try:
    with open(path,"r") as f: ext=json.load(f).get("resource_extension","").lower()
   except Exception: ext=""
  for resource_ext in RESOURCE_TYPES:
   if ext==resource_ext: return {"type":resource_ext,"supported":True}
  return {"type":ext,"supported":False}
 def plan(self,path,goal="analyze"):
  kind=self.classify(path)
  if not kind["supported"]:
   return {"status":"needs_review","path":path,"steps":[],"warnings":["Unknown resource type; no parser will be guessed."]}
  steps=[{"operation":"check","purpose":"Validate binary structure"},
         {"operation":"analyze","purpose":"Inspect format-specific structure and preserved unknown data"}]
  if goal in ("edit","rebuild","export"):
   steps.append({"operation":"dependency_scan","purpose":"Review linked resources"})
   steps.append({"operation":"encode","purpose":"Write a separate output after explicit confirmation","requires_confirmation":True})
  return {"status":"planned","path":path,"resource":kind,"goal":goal,"steps":steps,
          "safety":{"never_overwrite_source":True,"preserve_unknown_bytes":True,"guess_unknown_types":False}}
 def analyze(self,path):
  plan=self.plan(path)
  if plan["status"]!="planned": return plan
  result=dispatch("analyze",path,includes_dir=self.includes_dir)
  self.history.append({"time":time.time(),"path":path,"result":result})
  siblings=[]
  folder=os.path.dirname(os.path.abspath(path)); stem=os.path.basename(path).lower()
  for name in os.listdir(folder):
   low=name.lower()
   if low.startswith(os.path.splitext(stem)[0]+".") and low!=stem:
    siblings.append(os.path.join(folder,name))
  result["dependency_candidates"]=sorted(siblings)
  result["assistant_summary"]={"next_step":"Inspect dependency candidates and review UNKNOWN sections before editing."}
  return result
 def execute(self,operation,path,output_path=None,confirmed=False):
  if operation in ("encode","write","rebuild") and not confirmed:
   return {"status":"NEEDS_CONFIRMATION","operation":operation,"message":"Writing requires explicit user confirmation."}
  result=dispatch(operation,path,output_path,self.includes_dir)
  self.history.append({"time":time.time(),"path":path,"result":result})
  return result
 def save_history(self,path):
  with open(path,"w") as f: json.dump(self.history,f,ensure_ascii=True,indent=2)
  return path
