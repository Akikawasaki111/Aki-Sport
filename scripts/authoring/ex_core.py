"""Gerüst für das Authoring der Übungsdaten.
Eine Übung = Stammdaten + Text-Familie (de/en) + Animation (Template + Parameter).
Die erzeugten JSON-Dateien in data/ sind danach die maßgebliche Quelle."""

EX = []        # alle Übungen
TEXT = {}      # Text-Familien

BREATH = {
    'brace': ('Vor jeder Wiederholung tief in den Bauch einatmen und den Rumpf anspannen. Erst nach der schwersten Phase ausatmen.',
              'Take a deep belly breath and brace before each rep. Exhale only after the hardest part.'),
    'std': ('Beim Absenken einatmen, in der anstrengenden Phase ausatmen.',
            'Inhale on the way down, exhale during the hardest part.'),
    'pull': ('Beim Strecken der Arme einatmen, beim Ziehen ausatmen.',
             'Inhale as your arms straighten, exhale as you pull.'),
    'hold': ('Ruhig und gleichmäßig weiteratmen. Die Luft nicht anhalten.',
             'Keep breathing slowly and evenly. Do not hold your breath.'),
    'cardio': ('Rhythmisch und tief atmen. Das Tempo so wählen, dass du noch kurze Sätze sprechen kannst, außer bei Intervallen.',
               'Breathe deeply and rhythmically. Pick a pace that still lets you speak short sentences, except during intervals.'),
    'stretch': ('Langsam und tief atmen. Mit jedem Ausatmen etwas tiefer in die Position sinken.',
                'Breathe slowly and deeply. Sink a little deeper into the position with every exhale.'),
    'power': ('Vor dem Zug einatmen und anspannen. Explosiv ausatmen, sobald die Hantel in der Endposition ist.',
              'Inhale and brace before the pull. Exhale forcefully once the weight is in the final position.'),
    'core': ('Beim Anspannen ausatmen, beim Zurückgehen einatmen.',
             'Exhale as you contract, inhale as you return.'),
}


def T(key, de_steps, en_steps, de_mist, en_mist, de_tips, en_tips, breath='std'):
    """Text-Familie anlegen. breath: Schlüssel aus BREATH oder (de, en)."""
    assert 4 <= len(de_steps) <= 7 and len(de_steps) == len(en_steps), key
    assert 2 <= len(de_mist) <= 4 and len(de_mist) == len(en_mist), key
    assert 1 <= len(de_tips) <= 3 and len(de_tips) == len(en_tips), key
    b = BREATH[breath] if isinstance(breath, str) else breath
    TEXT[key] = {
        'instructions': {'de': de_steps, 'en': en_steps},
        'commonMistakes': {'de': de_mist, 'en': en_mist},
        'tips': {'de': de_tips, 'en': en_tips},
        'breathing': {'de': b[0], 'en': b[1]},
    }


def X(group, id, de, en, aliases, cat, mech, force, prim, sec, eq, diff, track, sets, rng, anim, text,
      uni=False, var=None, sub=None, props=None):
    """Übung anlegen. anim = (template, params). text = Familienname; sub ersetzt {platzhalter}."""
    EX.append(dict(group=group, id=id, de=de, en=en, aliases=aliases, cat=cat, mech=mech, force=force,
                   prim=prim, sec=sec, eq=eq, diff=diff, track=track, sets=sets, rng=rng, anim=anim,
                   text=text, uni=uni, var=var, sub=sub or {}, props=props))
