def retarget_hook_trust(original_keys, new_keys):
    # Retain original project-local trust keys
    retained_keys = original_keys.copy()
    # Logic to merge new keys while keeping the original ones
    for key in new_keys:
        if key not in retained_keys:
            retained_keys[key] = new_keys[key]
    return retained_keys


def merge_codex_hook_trust_back(successful_boots):
    if not successful_boots:
        # Prevent overwriting accepted trust with stale entries
        return
    # Logic to merge trust keys back into the system
