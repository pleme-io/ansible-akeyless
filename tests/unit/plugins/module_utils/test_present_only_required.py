from __future__ import absolute_import, division, print_function
__metaclass__ = type

import ast
import importlib.util
import sys
from pathlib import Path

import pytest

arg_spec = pytest.importorskip("ansible.module_utils.common.arg_spec")

REPO_ROOT = Path(__file__).resolve().parents[4]
HELPER_PATH = REPO_ROOT / "plugins" / "module_utils" / "akeyless_client.py"
MODULES_DIR = REPO_ROOT / "plugins" / "modules"
AUTH = {"access_id": "p-x", "access_key": "k-x"}


def _load_helper():
    spec = importlib.util.spec_from_file_location(
        "akeyless_client_present_only_under_test", HELPER_PATH
    )
    mod = importlib.util.module_from_spec(spec)
    sys.modules["akeyless_client_present_only_under_test"] = mod
    spec.loader.exec_module(mod)
    return mod


def _crud_modules():
    out = []
    for path in sorted(MODULES_DIR.glob("*.py")):
        tree = ast.parse(path.read_text())
        spec = None
        call = None
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "argument_spec" for t in node.targets
            ):
                spec = ast.literal_eval(node.value)
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "run_standard_crud":
                call = {kw.arg: ast.literal_eval(kw.value) for kw in node.keywords
                        if kw.arg in ("sdk_delete", "read_key", "required_if")}
        if spec is not None and call is not None:
            out.append((path.stem, spec, call))
    return out


CRUD = _crud_modules()


def _validate(helper, spec, call, params, accepted=frozenset()):
    helper._model_accepted_kwargs = lambda name: accepted
    helper.HAS_AKEYLESS = True
    read_key = call.get("read_key", "name")
    new_spec, gates = helper._present_only_required(spec, call["sdk_delete"][0], read_key)
    gates = list(call.get("required_if") or []) + gates
    validator = arg_spec.ArgumentSpecValidator(new_spec, required_if=gates or None)
    return [str(e) for e in validator.validate(dict(AUTH, **params)).errors.errors]


def test_crud_sweep_is_not_empty():
    assert len(CRUD) > 100


@pytest.mark.parametrize("stem,spec,call", CRUD, ids=[c[0] for c in CRUD])
def test_absent_needs_only_the_read_key(stem, spec, call):
    helper = _load_helper()
    read_key = call.get("read_key", "name")
    params = {read_key: "/x"} if read_key in spec else {}
    errors = _validate(helper, spec, call, dict(params, state="absent"))
    assert not errors, errors


def test_static_secret_absent_without_value():
    helper = _load_helper()
    _, spec, call = next(c for c in CRUD if c[0] == "static_secret")
    assert not _validate(helper, spec, call, {"name": "/s", "state": "absent"})


def test_static_secret_present_still_requires_value():
    helper = _load_helper()
    _, spec, call = next(c for c in CRUD if c[0] == "static_secret")
    errors = _validate(helper, spec, call, {"name": "/s", "state": "present"})
    assert any("value" in str(e) for e in errors)


def test_delete_model_fields_stay_required():
    helper = _load_helper()
    _, spec, call = next(c for c in CRUD if c[0] == "role_auth_method_assoc")
    accepted = frozenset({"am_name", "role_name", "token"})
    errors = _validate(helper, spec, call, {"name": "/r", "state": "absent"}, accepted)
    assert errors


def test_target_ssh_present_requires_a_credential():
    helper = _load_helper()
    _, spec, call = next(c for c in CRUD if c[0] == "target_ssh")
    errors = _validate(helper, spec, call, {"name": "/t", "state": "present"})
    assert any("private_key" in str(e) for e in errors)
    assert not _validate(helper, spec, call, {"name": "/t", "state": "present", "ssh_password": "p"})
