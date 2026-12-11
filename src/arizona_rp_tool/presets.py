"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Vehicle List': 'Vehicle List for Arizona RP.',
    'Family Checklist': 'Preset Family Checklist on the Arizona RP page.',
    'Job Menu': 'Preset Job Menu on the Arizona RP page.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# z7mt-2e16
