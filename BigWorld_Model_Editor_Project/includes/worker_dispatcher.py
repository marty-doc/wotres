# -*- coding: utf-8 -*-
"""Subprocess router for format-specific workers. Python 2.7 / 3.x."""
from __future__ import print_function
import os,sys,json,subprocess

WORKERS={
    ".model":"model_worker.py",
    ".visual_processed":"visual_processed_worker.py",
    ".primitives_processed":"primitives_processed_worker.py",
    ".obj":"obj_worker.py",
    ".mtl":"mtl_worker.py",
    ".dds":"dds_worker.py"
}

class DispatchError(Exception):
    pass

import threading

def _communicate_with_timeout(proc, payload, timeout_seconds):
    """Drain worker pipes and terminate a worker that does not return in time."""
    try:
        try:
            return proc.communicate(payload, timeout=timeout_seconds)
        except TypeError:
            # Python 2.7 has no communicate(timeout=...). Use a daemon reader.
            pass
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.communicate()
            raise DispatchError("Worker timed out after %s seconds" % timeout_seconds)

        state = {}
        finished = threading.Event()

        def _communicate():
            try:
                state["output"] = proc.communicate(payload)
            except Exception as error:
                state["error"] = error
            finally:
                finished.set()

        reader = threading.Thread(target=_communicate)
        reader.daemon = True
        reader.start()
        finished.wait(timeout_seconds)
        if not finished.is_set():
            try:
                proc.kill()
            except Exception:
                pass
            finished.wait(5.0)
            raise DispatchError("Worker timed out after %s seconds" % timeout_seconds)
        if "error" in state:
            raise state["error"]
        return state.get("output", ("", ""))
    except DispatchError:
        raise

def detect_worker(path, includes_dir):
    ext=os.path.splitext(path)[1].lower()
    if ext==".json":
        try:
            with open(path,"r") as f:
                doc=json.load(f)
            ext=doc.get("resource_extension","").lower()
        except Exception:
            ext=""
    if ext in WORKERS:
        return os.path.join(includes_dir,WORKERS[ext]),False
    if ext==".xml":
        return os.path.join(includes_dir,"packed_section_worker.py"),True
    raise DispatchError("No specialized worker for input: %s"%path)

def dispatch(operation,source_path,destination_path=None,includes_dir=None,options=None,timeout_seconds=120):
    includes_dir=includes_dir or os.path.dirname(os.path.abspath(__file__))
    op=str(operation).lower()
    extension=os.path.splitext(source_path)[1].lower()
    if op in ("optimize","analyze") and extension==".dds":
        worker=os.path.join(includes_dir,"dds_texture_processor.py")
        legacy=False
    else:
        worker,legacy=detect_worker(source_path,includes_dir)
    if op=="validate":
        op="check"
    if legacy:
        request={"operation":op.upper(),"source_path":source_path,"destination_path":destination_path}
    else:
        request={"operation":op,"input_path":source_path,"output_path":destination_path}
    if options and not legacy:
        request.update(options)
    payload=json.dumps(request)
    if not isinstance(payload,bytes):
        payload=payload.encode("utf-8")
    proc=subprocess.Popen([sys.executable,worker,"--stdio"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    try:
        stdout,stderr=_communicate_with_timeout(proc,payload,timeout_seconds)
    except DispatchError:
        raise
    except Exception as error:
        try:
            proc.kill()
        except Exception:
            pass
        raise DispatchError("Worker communication failed: %s"%error)
    try:
        lines=stdout.decode("utf-8","replace").strip().splitlines()
        response=json.loads(lines[-1]) if lines else {}
    except Exception:
        raise DispatchError("Worker returned invalid JSON (exit=%s): %s"%(proc.returncode,stderr.decode("utf-8","replace")))
    response["process_exit_code"]=proc.returncode
    response["source_file"]=source_path
    response["output_file"]=response.get("output_path") or response.get("result_path") or destination_path
    response["error_code"]=response.get("error_code") or response.get("code")
    response["status"]=str(response.get("status","error")).upper()
    if stderr:
        response["stderr"]=stderr.decode("utf-8","replace")
    return response
