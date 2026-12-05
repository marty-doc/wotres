# -*- coding: utf-8 -*-
from __future__ import print_function
import os,sys,tempfile,io,json,struct,subprocess

PROJECT_ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0,PROJECT_ROOT)

from includes import model_worker, visual_processed_worker, primitives_processed_worker, obj_worker, mtl_worker, dds_worker, dds_texture_processor
from includes.worker_dispatcher import dispatch, _communicate_with_timeout, DispatchError

SAMPLES=os.path.join(PROJECT_ROOT,"samples")

def require(condition,message):
    if not condition:
        raise AssertionError(message)


def run_dispatch_timeout_smoke():
    process=subprocess.Popen(
        [sys.executable, "-c", "import time; time.sleep(5)"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    started=__import__("time").time()
    try:
        try:
            _communicate_with_timeout(process, b"", 1)
            raise AssertionError("Worker timeout was not enforced")
        except DispatchError as error:
            require("timed out" in str(error).lower(),
                    "Unexpected timeout error: " + str(error))
    finally:
        if process.poll() is None:
            process.kill()
    elapsed=__import__("time").time()-started
    require(elapsed < 4, "Worker timeout took too long: %s seconds" % elapsed)
    print("Worker timeout smoke test passed")


def run_mtl_smoke():
    folder=tempfile.mkdtemp(prefix="bw_mtl_smoke_")
    source=os.path.join(folder,"materials.mtl")
    output=os.path.join(folder,"materials.roundtrip.mtl")
    json_path=os.path.join(folder,"materials.mtl.json")
    with io.open(source,"w",encoding="utf-8") as handle:
        handle.write(u"newmtl Paint\nKd 0.8 0.1 0.05\nNs 32\nmap_Kd -s 1 1 1 \"textures/red paint.dds\"\nvendor_custom 1 2\nnewmtl Glass\nTr 0.25\n")
    decoded=mtl_worker.run_worker({"operation":"decode","input_path":source,"output_path":json_path})
    require(decoded.get("status")=="success","MTL decode failed: "+str(decoded))
    with io.open(json_path,"r",encoding="utf-8") as handle:
        doc=json.load(handle)
    stats=mtl_worker.validate_document(doc)
    require(stats["material_count"]==2,"MTL material count mismatch")
    require(doc["materials"]["Paint"]["properties"]["Kd"]==[0.8,0.1,0.05],"MTL Kd mismatch")
    require(len(doc["unsupported_records"])==1,"Unknown MTL directive was not preserved")
    result=mtl_worker.run_worker({"operation":"roundtrip","input_path":source,"output_path":output})
    require(result.get("status")=="success" and result.get("details",{}).get("semantic_equal"),"MTL roundtrip failed: "+str(result))
    routed=dispatch("analyze",source,includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(routed.get("status")=="SUCCESS","MTL dispatch failed: "+str(routed))
    from includes.orchestrator.editor_assistant import EditorAssistantOrchestrator
    assistant=EditorAssistantOrchestrator(includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(assistant.classify(source).get("supported"),"Assistant did not recognize MTL")


def run_dds_smoke():
    folder=tempfile.mkdtemp(prefix="bw_dds_smoke_")
    source=os.path.join(folder,"texture.dds")
    json_path=os.path.join(folder,"texture.dds.json")
    roundtrip_path=os.path.join(folder,"texture.roundtrip.dds")
    exported_path=os.path.join(folder,"texture.exported.dds")

    # Minimal legacy DXT1 DDS: 4x2 pixels, one 8-byte compressed block.
    pixel_format=[32,4,struct.unpack("<I",b"DXT1")[0],0,0,0,0,0]
    values=[124,0x1007,2,4,8,0,0]+([0]*11)+pixel_format+[0x1000,0,0,0,0]
    raw=b"DDS "+struct.pack("<31I",*values)+b"12345678"
    with open(source,"wb") as handle:
        handle.write(raw)

    decoded=dds_worker.run_worker({"operation":"decode","input_path":source,"output_path":json_path})
    require(decoded.get("status")=="success","DDS decode failed: "+str(decoded))
    with io.open(json_path,"r",encoding="utf-8") as handle:
        document=json.load(handle)
    stats=dds_worker.validate_document(document)
    require(stats["header"]["width"]==4 and stats["header"]["height"]==2,
            "DDS dimensions were parsed incorrectly")
    require(stats["header"]["pixel_format"]["fourcc"]=="DXT1",
            "DDS FourCC was parsed incorrectly")
    require(stats["data"]==raw,"DDS typed JSON did not preserve the original bytes")

    roundtrip=dds_worker.run_worker({"operation":"roundtrip","input_path":source,"output_path":roundtrip_path})
    require(roundtrip.get("status")=="success" and roundtrip.get("details",{}).get("byte_identical_to_source"),
            "DDS binary roundtrip failed: "+str(roundtrip))
    exported=dds_worker.run_worker({"operation":"encode","input_path":json_path,"output_path":exported_path})
    require(exported.get("status")=="success","DDS encode failed: "+str(exported))
    with open(exported_path,"rb") as handle:
        require(handle.read()==raw,"DDS encode changed source bytes")

    routed=dispatch("analyze",source,includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(routed.get("status")=="SUCCESS","DDS dispatcher routing failed: "+str(routed))
    routed_json=dispatch("analyze",json_path,includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(routed_json.get("status")=="SUCCESS","DDS JSON dispatcher routing failed: "+str(routed_json))
    from includes.orchestrator.editor_assistant import EditorAssistantOrchestrator
    assistant=EditorAssistantOrchestrator(includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(assistant.classify(source).get("supported"),"Assistant did not recognize DDS")
    require(assistant.classify(json_path).get("supported"),"Assistant did not recognize typed DDS JSON")

def run_dds_texture_processor_smoke():
    folder=tempfile.mkdtemp(prefix="bw_dds_optimizer_smoke_")
    source=os.path.join(folder,"sample_AM.dds")
    special=os.path.join(folder,"sample_ID.dds")
    output=os.path.join(folder,"optimized_AM.dds")
    pixel_format=[32,4,struct.unpack("<I",b"DXT1")[0],0,0,0,0,0]
    values=[124,0x1007,2,4,8,0,0]+([0]*11)+pixel_format+[0x1000,0,0,0,0]
    raw=b"DDS "+struct.pack("<31I",*values)+b"12345678"
    for path in (source,special):
        with open(path,"wb") as handle:
            handle.write(raw)

    header=dds_worker.parse_dds(raw)
    plan=dds_texture_processor.recommend(header,"AM","small")
    require(plan["target_format"]=="BC1_UNORM","AM DXT1 recommendation must be BC1")
    require(plan["max_dimension"]==512,"Small profile AM limit mismatch")
    require(dds_texture_processor.classify_texture(source)=="AM","AM role detection failed")
    require(dds_texture_processor.classify_texture(special)=="ID","ID role detection failed")
    require(dds_texture_processor.estimate_texture_bytes(4,2,8,1)==8,
            "BC1 GPU memory estimate mismatch")

    skipped=dds_texture_processor.run_worker({
        "operation":"optimize","input_path":special,"output_path":output
    })
    require(skipped.get("status")=="skipped","ID textures must be preserved by default")
    require(not os.path.exists(output),"Special texture optimization unexpectedly wrote output")

    # An explicit BC5 request for DXT5nm is rejected before invoking texconv.
    anm=os.path.join(folder,"sample_ANM.dds")
    dxt5_format=[32,4,struct.unpack("<I",b"DXT5")[0],0,0,0,0,0]
    dxt5_values=[124,0x1007,4,4,16,0,0]+([0]*11)+dxt5_format+[0x1000,0,0,0,0]
    dxt5_raw=b"DDS "+struct.pack("<31I",*dxt5_values)+b"1234567890abcdef"
    with open(anm,"wb") as handle:
        handle.write(dxt5_raw)
    blocked=dds_texture_processor.run_worker({
        "operation":"optimize","input_path":anm,
        "output_path":os.path.join(folder,"anm_BC5.dds"),
        "target_format":"BC5_UNORM","normal_map_layout":"rg"
    })
    require(blocked.get("status")=="error" and "channel repacking" in blocked.get("error",""),
            "Unsafe DXT5nm-to-BC5 conversion was not blocked")

    analyzed=dispatch("analyze",source,includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(analyzed.get("status")=="SUCCESS","DDS analysis route failed")
    analysis_plan=(analyzed.get("details") or {}).get("plan") or {}
    require(analysis_plan.get("source_width")==4 and analysis_plan.get("source_height")==2,
            "DDS analysis did not return source dimensions")
    require(analysis_plan.get("role")=="AM","DDS analysis did not classify texture role")
    routed=dispatch("optimize",special,output,includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(routed.get("status")=="SKIPPED","DDS optimize operation was not routed to texture processor")
    print("DDS texture processor smoke tests passed: role detection, profiles, BC estimates and safe skips")

def run_obj_smoke():
    folder=tempfile.mkdtemp(prefix="bw_obj_smoke_")
    obj_path=os.path.join(folder,"quad.obj")
    mtl_path=os.path.join(folder,"quad.mtl")
    json_path=os.path.join(folder,"quad.scene.json")
    roundtrip_path=os.path.join(folder,"quad.roundtrip.obj")
    exported_path=os.path.join(folder,"quad.exported.obj")
    with io.open(mtl_path,"w",encoding="utf-8") as handle:
        handle.write(u"newmtl matte\nKd 0.8 0.7 0.6\nNs 16\n")
    with io.open(obj_path,"w",encoding="utf-8") as handle:
        handle.write(
            u"# OBJ worker test\n"
            u"mtllib quad.mtl\n"
            u"o TestQuad\n"
            u"v 0 0 0\n"
            u"v 1 0 0\n"
            u"v 1 1 0\n"
            u"v 0 1 0\n"
            u"vt 0 0\nvt 1 0\nvt 1 1\nvt 0 1\n"
            u"vn 0 0 1\n"
            u"g Front\nusemtl matte\ns 1\n"
            u"f -4/1/1 -3/2/1 -2/3/1 -1/4/1\n"
        )
    decoded=obj_worker.run_worker({
        "operation":"decode","input_path":obj_path,"output_path":json_path
    })
    require(decoded.get("status")=="success","OBJ decode failed: "+str(decoded))
    with io.open(json_path,"r",encoding="utf-8") as handle:
        document=json.load(handle)
    stats=obj_worker.validate_document(document)
    require(stats["vertex_count"]==4,"OBJ vertex count mismatch")
    require(stats["triangle_count"]==2,"OBJ quad was not triangulated")
    require(stats["uv_count"]==4,"OBJ UV data was not read")
    require(stats["material_count"]==1,"OBJ MTL material was not read")

    roundtrip=obj_worker.run_worker({
        "operation":"roundtrip","input_path":obj_path,"output_path":roundtrip_path
    })
    require(roundtrip.get("status")=="success","OBJ round-trip failed: "+str(roundtrip))
    require(roundtrip.get("details",{}).get("semantic_equal"),
            "OBJ round-trip changed supported geometry data")

    exported=obj_worker.run_worker({
        "operation":"encode","input_path":json_path,"output_path":exported_path
    })
    require(exported.get("status")=="success","OBJ export failed: "+str(exported))
    analyzed=dispatch("analyze",obj_path,includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(analyzed.get("status")=="SUCCESS","OBJ subprocess routing failed: "+str(analyzed))
    routed_export=dispatch("encode",json_path,
                           os.path.join(folder,"quad.routed.obj"),
                           includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(routed_export.get("status")=="SUCCESS","OBJ JSON routing failed: "+str(routed_export))
    checked=dispatch("check",obj_path,includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(checked.get("status")=="SUCCESS","OBJ validation routing failed: "+str(checked))
    from includes.orchestrator.editor_assistant import EditorAssistantOrchestrator
    assistant=EditorAssistantOrchestrator(includes_dir=os.path.join(PROJECT_ROOT,"includes"))
    require(assistant.classify(obj_path).get("supported"),"Assistant did not recognize OBJ resources")
    print("OBJ worker smoke tests passed: OBJ/MTL, negative indices, n-gon triangulation, JSON interchange and subprocess routing")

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
                             "raw_base64":base64.b64encode(opaque).decode("ascii")}]}
    }
    packed,_=model_worker.encode_document(document)
    decoded=model_worker.PackedSectionDecoder(packed).decode()
    packed_again,_=model_worker.encode_document({
        "format":"BigWorldPackedSection","record_layout":decoded["record_layout"],
        "root":decoded["root"]
    })
    require(packed==packed_again,"Unknown value bytes were not preserved")

    run_dispatch_timeout_smoke()
    run_obj_smoke()
    run_mtl_smoke()
    run_dds_smoke()
    run_dds_texture_processor_smoke()
    print("Worker smoke tests passed: BigWorld formats, OBJ/MTL/DDS, subprocess routing, UNKNOWN byte preservation")

if __name__=="__main__":
    run()
