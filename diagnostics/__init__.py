"""Diagnostics instrumentation for HA_8.1_ cycle execution."""

def diag_trace(result):
    return "\n".join(result["state"]["trace"])
