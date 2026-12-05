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

    # Decoded typed JSON must be accepted by the same specialized worker and router.
    from includes.orchestrator.editor_assistant import EditorAssistantOrchestrator
    assistant=EditorAssistantOrchestrator(includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    for module,path in ((model_worker,model),(visual_processed_worker,visual),
                        (primitives_processed_worker,primitives)):
        json_path=os.path.join(tempfile.gettempdir(),os.path.basename(path)+".assistant-smoke.json")
        decoded=module.run_worker({"operation":"decode","input_path":path,"output_path":json_path})
        require(decoded.get("status")=="success","Typed JSON decode failed: "+str(decoded))
        analyzed=module.run_worker({"operation":"analyze","input_path":json_path})
        require(analyzed.get("status")=="success","Typed JSON analysis failed: "+str(analyzed))
        routed=dispatch("analyze",json_path,includes_dir=os.path.join(PROJECT_ROOT,"includes"))
        require(routed.get("status")=="SUCCESS","Typed JSON subprocess routing failed: "+str(routed))
        require(assistant.classify(json_path).get("supported"),"Assistant did not recognize typed JSON")

    # Synthetic unknown value: decoding and re-encoding must retain its exact bytes.
    import base64
    opaque=b"\x00\xff\x10"
    opaque_text=u"\x00\u00ff\x10"
    document={
        "format":"BigWorldPackedSection","record_layout":"HI",
        "resource_extension":".model",
        "root":{"name":"root","node_kind":"section","type":"section","type_id":0,
                "children":[{"name":"opaque","node_kind":"value","type":"unknown",
                             "type_id":7,"value":opaque_text,"original_value":opaque_text,
                             "raw_base64":base64.b64encode(opaque).decode("ascii")}]
               }
    }
    packed,_=model_worker.encode_document(document)
    decoded=model_worker.PackedSectionDecoder(packed).decode()
    packed_again,_=model_worker.encode_document({
        "format":"BigWorldPackedSection","record_layout":decoded["record_layout"],
        "root":decoded["root"]
    })
    require(packed==packed_again,"Unknown value bytes were not preserved")

    print("Worker smoke tests passed: three formats, subprocess routing, UNKNOWN byte preservation")

if __name__=="__main__":
    run()
