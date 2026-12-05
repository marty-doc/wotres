# -*- coding: utf-8 -*-
from __future__ import print_function
import os,sys,tempfile

PROJECT_ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0,PROJECT_ROOT)

from includes import model_worker, visual_processed_worker, primitives_processed_worker
from includes.worker_dispatcher import dispatch

SAMPLES=os.path.join(PROJECT_ROOT,"samples")

def require(condition,message):
    if not condition:
        raise AssertionError(message)

def run():
    model=os.path.join(SAMPLES,"cylinder1.model")
    visual=os.path.join(SAMPLES,"cylinder1.visual_processed")
    primitives=os.path.join(SAMPLES,"cylinder1.primitives_processed")
    for path in (model,visual,primitives):
        require(os.path.isfile(path),"Missing sample: "+path)

    for module,path in ((model_worker,model),(visual_processed_worker,visual)):
        result=module.run_worker({"operation":"analyze","input_path":path})
        require(result.get("status")=="success","Analyze failed: "+str(result))
        roundtrip=os.path.join(tempfile.gettempdir(),os.path.basename(path)+".smoke.roundtrip")
        result=module.run_worker({"operation":"roundtrip","input_path":path,"output_path":roundtrip})
        require(result.get("status")=="success","PackedSection roundtrip failed: "+str(result))
        require(result.get("details",{}).get("semantic_equal"),"PackedSection semantic tree changed")

    output=os.path.join(tempfile.gettempdir(),"cylinder1.smoke.primitives_processed")
    result=primitives_processed_worker.run_worker({"operation":"roundtrip","input_path":primitives,"output_path":output})
    require(result.get("status")=="success","Primitives roundtrip failed: "+str(result))
    require(result.get("details",{}).get("byte_identical_to_source") is True,
            "Primitives container did not round-trip byte-identically")

    for path in (model,visual,primitives):
        result=dispatch("analyze",path,includes_dir=os.path.join(PROJECT_ROOT,"includes"))
        require(result.get("status")=="SUCCESS","Subprocess dispatch failed: "+str(result))
    print("Worker smoke tests passed: model, visual_processed, primitives_processed, subprocess routing")

if __name__=="__main__":
    run()
