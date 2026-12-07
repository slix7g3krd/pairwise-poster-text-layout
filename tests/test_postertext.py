import pytest
import ai.postertext as mod

CASES = [
    ("pst_textbox_constraint", (1,)),
    ("pst_font_hierarchy", (1,)),
    ("pst_cjk_embed", (1,)),
    ("pst_ratio_relayout", (1,)),
    ("pst_vector_export", (1,)),
    ("pst_overflow_shrink", (1,)),
    ("load_postertext", (1,)),
    ("build_postertext", (1,)),
    ("render_postertext", (1,)),
    ("validate_postertext", (1,)),
    ("metrics_postertext", (1,)),
    ("audit_postertext", (1,)),
    ("fallback_postertext", (1,)),
    ("determinism_postertext", (1,)),
    ("replay_postertext", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
