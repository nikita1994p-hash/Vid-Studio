"""NICHE_KIND 'stories': the funny, ugly truth of how money is really made - true business stories,
confessions and sketches with dark humour, instead of 'start this business for $500'.

Why (YouTube research, December 2026): the Shorts of small faceless channels that took off in this niche
open on a strange fact, not on a price; every step fixes one problem and causes the next one; the pictures
are one drawn world, not stock photos; the last line stings. STORY_FORMAT rotates four ways to tell it by
episode, and the References page compares how each one holds viewers (learn.py).
"""
import re

FORMATS = {
    "war-story": {
        "label": "True story, step by step",
        "rules": [
            "FORMAT 'war-story': a TRUE story told as an arms race. Somebody wants money, somebody or something",
            "stands in the way. Every scene is one move and its backfire: 'So they... But...'. It gets more absurd",
            "with every scene. Third person, past tense, the narrator is dry and slightly disgusted.",
        ],
    },
    "you-run-it": {
        "label": "You run the business",
        "rules": [
            "FORMAT 'you-run-it': the viewer IS the owner. Second person, present tense: 'You sell a hot dog and",
            "lose money on it. So you...'. Every fix loses money again in a dumber way, until the one trick that",
            "makes the whole thing print cash. The narrator mocks you while you do it ('Nice try.').",
            "The last body scene names the real company or business it was all along.",
        ],
    },
    "confession": {
        "label": "The boss confesses",
        "rules": [
            "FORMAT 'confession': a cynical, tired boss of this kind of business confesses the scheme in first",
            "person, proud of it: 'I sell printers at a loss. Relax, I'm not an idiot.' The boss is a made-up,",
            "nameless character; never put invented words in the mouth of a real person. The facts are real.",
        ],
    },
    "sketch": {
        "label": "Sketch, two voices",
        "rules": [
            "FORMAT 'sketch': a tiny comedy scene of two people, e.g. a boss and a new employee, or a salesman",
            "and a customer. Each scene is ONE spoken line by ONE of them, said exactly as they say it, with no",
            "'he said' and no name in front. speaker is 'narrator' for the boss or seller and 'other' for the",
            "second person; they take turns. The second person asks what the viewer thinks and slowly loses",
            "faith in humanity. The absurd thing they talk about is how the business REALLY works.",
        ],
    },
}
ORDER = ["war-story", "you-run-it", "sketch", "confession"]

HOOK_RULES = [
    "Open on the strangest TRUE fact of the story, in the middle of the action. No warm-up, no question to the "
    "audience, no 'did you know', no 'imagine'.",
    "A stranger with no interest in business must want to know what happened next.",
    "Name the thing (popcorn, a coffin, a hot dog), never the category ('a business', 'a company').",
    "Do not explain the trick in the hook. At most two hooks may be questions.",
]

HOOKS = [
    {"id": "caught-red-handed", "name": "Caught Red-Handed", "shape": "Somebody was robbed, cheated or fooled, in one image.",
     "example": "A guy sold the Eiffel Tower for scrap. Then he tried it again."},
    {"id": "wrong-business", "name": "Wrong Business", "shape": "X is not in the business you think it is.",
     "example": "Movie theaters don't sell movies. They sell popcorn in the dark."},
    {"id": "loses-money", "name": "Loses Money on Purpose", "shape": "They lose money on every single one, and they are thrilled.",
     "example": "This hot dog has cost a dollar fifty since 1985, and one boss threatened murder over it."},
    {"id": "stupid-worked", "name": "Stupid, and It Worked", "shape": "The dumbest idea, then the number it made.",
     "example": "He put a rock in a box, called it a pet, and sold a million of them."},
    {"id": "genius-backfire", "name": "Genius Backfires", "shape": "A smart plan, then the first sign of the disaster.",
     "example": "The city paid people for dead rats. So people started breeding rats."},
    {"id": "dirty-confession", "name": "Dirty Confession", "shape": "The seller admits it, first person.",
     "example": "I'm going to sell you a printer, and then I'm going to ruin your life."},
    {"id": "last-breath", "name": "They Got You There Too", "shape": "Money is made where nobody dares to look.",
     "example": "Even dead, you're a customer. And the markup is the best part."},
    {"id": "turned-down", "name": "Turned It Down", "shape": "Somebody said no to a fortune, with the detail that hurts.",
     "example": "Blockbuster could have bought Netflix. They tried not to laugh."},
]

SWEARING = {
    "off": ["LANGUAGE - clean: no swear words at all."],
    "mild": ["LANGUAGE - salty: 'hell', 'damn', 'crap', 'ass', 'pissed off' where a person would really say them,",
             "two or three times in the video, never as filler."],
    "strong": ["LANGUAGE - adult: talk like a funny friend in a bar. 'shit', 'bullshit', 'ass', 'damn', 'bastard' where they",
               "land a joke, three to five times in the video, and at most ONE 'fuck' in the whole body, saved for the best",
               "line. Swear at the scheme or the bill, never at a group of people. The hook has nothing stronger than",
               "'damn' or 'hell'. Titles, description, tags, on_screen, cover_lines and comment stay clean."],
}

HUMOR = [
    "HUMOUR - dark, dry and specific. Every scene has a laugh or a sting: an understatement, a brutally honest",
    "comparison, a consequence nobody wanted. The joke comes out of the true fact; it never replaces it. No puns,",
    "no 'spoiler alert', no 'plot twist', no 'let that sink in', no jokes you have heard before.",
    "Death, greed, divorce, bankruptcy and human stupidity are fair game. Never: slurs, jokes about race, religion,",
    "gender, disability or orientation, sexual scenes, children as the target, real victims of a tragedy, or how to",
    "commit a crime.",
]

RULES = """\
# Script rules for 'stories' (NICHE_KIND = stories). Lines that start with # are notes; the AI never sees them.
# 25.12.2026: the new format. The old rules are kept in script_rules.business.md.

Shape: HOOK -> TROUBLE -> it gets worse -> it gets worse again -> THE TRICK -> STING. The sting is the last thing said.
It is a story told by the funniest, most cynical person at the bar, who happens to know how money works.

1. HOOK (first 3 seconds): the strangest true fact, in the middle of the action.
2. TROUBLE (scene 1): who wants the money and what is in the way. Straight in; the hook already set the scene.
3. MIDDLE: each scene is one move and the problem it causes. Join scenes with 'so', 'but', 'until' - if two scenes
   could be joined with 'and then', cut one of them. Every scene tells the viewer something they did not know.
4. THE TRICK (the scene before the last): the moment it clicks - where the money really comes from.
5. STING (last body scene): one short line that turns the whole story into a joke or a slap, the line people repeat
   to a friend. Never advice, never a moral, never 'so next time you...'.

How it sounds:
- short sentences, most under 12 words; now and then one of three words;
- concrete things, not ideas: 'a cheese sandwich in a foam box', not 'poor catering';
- the listener never waits: no summary, no repeat, no 'here's the thing', no 'but wait'.

Truth:
- names, dates, prices and results are real and widely reported. If you are not sure of a figure, leave the figure
  out or say 'about'. Never invent a quote, a statistic, a lawsuit or a crime.
- people who are not public figures stay nameless ('one passenger', 'the owner').
- it is a story, not a lesson: no start-up costs, no 'you could start this too', no monthly profit ranges.
"""

SUBJECT = {
    "label": "Money stories (dark humour)",
    "subject": "story",
    "figures": "prices, dates, sums and results",
    "on_screen": "'$1.50 since 1985', 'Sold twice', '30,000 boxes of poop'",
    "on_screen_rule": "is EMPTY for most scenes; only the two or three scenes with a real number or a punchline get "
                      "one. It writes numbers as digits",
    "cover": "the most absurd word or number of the story (e.g. 'SOLD TWICE', '$1.50'), then the thing",
    "fact_focus": [
        "This is a comic retelling of a true business story. Jokes, sarcasm, exaggeration that nobody would take",
        "literally and swear words are NOT issues, and neither is a made-up nameless character. Check the claims",
        "presented as fact: names, dates, prices, sums, who did what, how the business earns money. Report as HIGH a",
        "wrong date, sum or person, an invented quote, or an accusation against a real person or company that is not",
        "publicly established. Also check that the same thing never gets two different numbers.",
        "Look hardest at what the LAW says and at what a kind of business is said to do to its customers: if a rule or",
        "regulator forbids it (a banned fee, a banned refusal), a line that shows it as normal practice is a HIGH issue.",
    ],
    "fact_fix": "the correct fact, or with the doubtful detail left out, and the joke kept",
    "hook_example": "'Movie theaters don't sell movies. They sell popcorn in the dark.'",
    "hook_stakes": "(robbed, sold, lost, ruined, sued, fooled)",
    "hook_strong": "A strong hook puts the strange thing in its first five words, has a conflict or a contradiction",
    "viewer_framing": "standing in the store, paying the bill, being the customer who fell for it",
    "topic_item": "one true business story or one dirty trick of a known kind of business",
    "topic_ok": [
        "- ok: a real, publicly known business story, scheme, flop or trick that can be told in under a minute.",
        "  Scams of the past, disasters and dark topics are FINE - the video tells the story, it does not teach it;",
    ],
    "topic_doubt": "invented or a debunked myth, about a private person, about victims of a recent tragedy, or too "
                   "vague to tell (e.g. 'Marketing')",
    "topic_words": 25,
    "keep_lines": "Keep every number, every name, every joke and the last line's sting; keep spoken numbers in words.",
}

SETTINGS = {   # what the format needs from the rest of the Studio
    "STORY_FORMAT": "rotate", "SWEARING": "strong",
    "BODY_SCENES": "7", "BODY_WORDS": "105-130", "HOOK_MAX_WORDS": "16", "HOOK_MIN_SCORE": "70", "MAX_PARTS": "1",
    "IMAGE_STYLE": "stop-motion clay animation film still, stylized cartoon characters, detailed colorful miniature "
                   "set filling the whole frame, bold saturated colors, warm cinematic light",
    "SHOTS_PER_SCENE": "2", "PIXABAY_SHOTS": "false", "POV_SHOTS": "false", "OVERLAY_STYLE": "number",
    "SHADE": "0.1", "END_TEASER": "false", "LOOP_ENDING": "false", "COMPARE_DAY": "off", "FACT_CHECK": "fix",
}

SCORING = [
    "Each hook is scored 0-100 on five things and the weakest one drags the score down: (1) CONCRETE - a thing you",
    "can see, a name or a number; (2) CONFLICT - somebody loses, cheats, is fooled, refuses or gets caught; (3) GAP -",
    "a contradiction or an unfinished event (but, then, again, on purpose, nobody, until), never explained with",
    "'because'; (4) FRONT - the strange thing is in the first five words; (5) 6-16 words. No need for 'you'.",
]

TITLES = [
    "TITLES - 5 options, max 60 characters, no swear words, sounding like the start of gossip: the thing first, then",
    "what is wrong with it (e.g. 'Movie Theaters Are Secretly Popcorn Shops', 'He Sold the Eiffel Tower. Twice.').",
    "Never 'How to', never a price to start, never an episode number (the Studio adds it).",
]

VISUALS = [
    "PICTURES - one drawn world in every scene: a funny miniature model world. Say in each prompt what is absurd in",
    "the picture; the picture carries half of the joke. One clear subject, a camera angle and light, and always a real",
    "PLACE around it that fills the frame (a showroom with curtains, a parking lot at night), never an empty backdrop.",
    "No price tags, invoices, signs, documents or law books: the image model writes gibberish on them.",
    "People are simple cartoon figures with big readable emotions. The main character (the boss, the owner, the 'you')",
    "is always the same and is described in full in every prompt he is in: 'a chubby round-headed cartoon man in a",
    "cheap brown suit with a crooked red tie'. Other people look clearly different. Never a likeness of a real person,",
    "never a real logo or brand name, no readable text, nothing sexual, no gore.",
    "hook_visual is the strangest moment of the story and makes sense in half a second.",
    "image_prompt_2 is the next beat of the same scene, the consequence or the reaction, never the same framing.",
]

PROMPT_CHECK = ("The pictures are cartoon-like miniature models, so simple cartoon characters with faces, simple poses and "
                "gestures are WANTED and fine: do not turn them into silhouettes. A rewrite keeps the visual joke, the place "
                "around the subject and the character's description word for word, clothes and tie included, and never "
                "repeats the style words.")

_CONFLICT = re.compile(
    r"\b(rob\w*|st[eo]al\w*|stole\w*|scam\w*|cheat\w*|fool\w*|trick\w*|trap\w*|lie[sd]?|lying|lost|los[ei]\w*|broke|bankrupt\w*|"
    r"ruin\w*|kill\w*|murder\w*|dead|die[sd]?|dying|threat\w*|sue[sd]?|lawsuit|illegal|jail|prison|arrest\w*|caught|fired|"
    r"refus\w*|laugh\w*|hate\w*|war|burn\w*|crash\w*|fail\w*|disaster|mistake|worst|wrong|fake\w*|poop|garbage|trash|"
    r"regret\w*|beg\w*|damn|hell|stupid\w*|dumb\w*|idiot\w*|not|never|don't|doesn't|isn't|aren't|didn't|can't|won't)\b", re.I)
_GAP = re.compile(r"\b(but|then|again|twice|until|except|on purpose|nobody|no one|still|instead|somehow|secretly|really|"
                  r"actually|why|how|never|not|don't|doesn't|isn't|aren't|even|without|only)\b", re.I)
_WARM = re.compile(r"^(so|hey|hi|today|imagine|have you|did you|do you|ever wonder\w*|what if|welcome|let's|let me|this is|"
                   r"there (is|was|are|were))\b", re.I)
_VAGUE = re.compile(r"\b(business|company|industry|people|thing|things|something|amazing|insane|crazy|incredible|secret|"
                    r"genius|money|profit|revenue|strategy|market)\b", re.I)
_CLOSED = re.compile(r"\b(because|so that|which means|the reason is)\b", re.I)
_NUM = re.compile(r"\$?\d")
_SMALL = {"the", "a", "an", "of", "in", "on", "to", "and", "is", "was", "are", "were", "it", "he", "she", "they", "you",
          "i", "his", "her", "their", "your", "this", "that", "for", "at", "by", "with", "has", "had", "have"}

DESCRIBE = {
    "CONCRETE": "a thing you can see, a name or a number; not 'a business', 'people', 'money', 'secret'",
    "CONFLICT": "somebody loses, cheats, is fooled, refuses, gets caught - or a flat denial ('they don't sell movies')",
    "GAP": "a contradiction or an unfinished event: but, then, again, on purpose, nobody, until; never 'because'",
    "FRONT": "the strange thing in the first five words; no 'Imagine', 'Did you know', 'There was'",
    "BREVITY": "6-16 words",
}
FIX = {
    "CONCRETE": "name the object, place or person and drop words like 'business', 'company', 'secret'",
    "CONFLICT": "say who gets robbed, fooled, ruined, sued or refused",
    "GAP": "add the contradiction or stop the sentence before the explanation",
    "FRONT": "move the strange thing into the first five words and cut the warm-up",
    "BREVITY": "6 to 16 words",
}


def score(text, topic_words=frozenset(), hook_max=16):
    """{property: 0-100} of a story hook. A lint like hookscore_shorts, not a prediction."""
    t = " ".join(text.split())
    words = re.findall(r"[a-z0-9'$]+", t.lower())
    n, first = len(t.split()), " ".join(t.split()[:5])
    if not words:
        return dict.fromkeys(DESCRIBE, 0)
    solid = [w for w in words if len(w) > 3 and w not in _SMALL and not _VAGUE.fullmatch(w)]
    names = re.findall(r"(?<=[a-z,] )[A-Z][a-z]+", t)
    concrete = 25 + 9 * min(len(solid), 5) + (20 if _NUM.search(t) else 0) + (15 if names else 0) \
        + (10 if topic_words & set(words) else 0) - 12 * len(_VAGUE.findall(t))
    conflict = 25 + 35 * min(len(_CONFLICT.findall(t)), 2)
    gap = 30 + 25 * min(len(_GAP.findall(t)), 2) + (15 if len(re.findall(r"[.!?]", t)) >= 2 else 0) \
        - (35 if _CLOSED.search(t) else 0)
    front = 10 if _WARM.search(t) else 45 + (25 if _NUM.search(first) else 0) + (20 if _CONFLICT.search(first) else 0) \
        + 12 * min(2, sum(w in solid for w in re.findall(r"[a-z0-9'$]+", first.lower()))) \
        - 15 * len(_VAGUE.findall(first))
    brevity = 100 if 6 <= n <= hook_max else max(30, 100 - (6 - n) * 15) if n < 6 else max(10, 100 - (n - hook_max) * 12)
    parts = {"CONCRETE": concrete, "CONFLICT": conflict, "GAP": gap, "FRONT": front, "BREVITY": brevity}
    return {k: max(0, min(100, v)) for k, v in parts.items()}


_STRONG = re.compile(r"\b(mother)?f+u+c+k\w*|\b(bull)?shit\w*|\bbitch\w*|\bbastards?\b|\bass(hole)?s?\b|\bpiss(ed|ing)?\b|\bcunt\w*", re.I)


def clean(text):
    """No swear words where YouTube punishes them: title, description, tags, cover, big on-screen text."""
    return re.sub(r"[ \t]+([,.!?])", r"\1", re.sub(r"[ \t]{2,}", " ", _STRONG.sub("", text or ""))).strip()


def clean_list(items):
    """Titles, tags, cover lines: one with a swear word is dropped whole; cut up only when nothing else is left."""
    good = [t for t in items if t and not _STRONG.search(t)]
    return good or [t for t in map(clean, items) if t]


JUDGE = ("You scroll YouTube Shorts late at night, bored, thumb moving, no interest in business. Below are the first "
         "sentences of the same video, one per version. Which ONE makes you stop because you must know what happened? "
         "Prefer a strange, concrete, true-sounding event with a person or a thing in it over a clever remark, a summary, "
         "a figure of speech or a line you only understand after the video. Answer with its number.")


SWEARS = re.compile(_STRONG.pattern + r"|\b(god)?damn(ed|it)?\b|\bhell\b|\bcrap(py)?\b", re.I)


def problems(lines, speakers, fmt, swearing):
    """What a finished body misses of its format, as orders for a rewrite. A light fallback model tends to skip
    exactly these two: a sketch without a second person, and an adult script without one swear word."""
    out, n = [], len(lines)
    if fmt == "sketch":
        others = [s.strip().lower() == "other" for s in speakers]
        if not n // 3 <= sum(others) <= n - n // 3 or any(others[i:i + 3] in ([True] * 3, [False] * 3) for i in range(n - 2)):
            out.append("It is not a dialogue. Make every line a spoken line of ONE of two people who answer each other and "
                       "take turns: speaker 'narrator' is the boss or seller, 'other' is the customer or new employee. "
                       "They say 'I' and 'you' to each other; nobody narrates or describes the scene.")
    said = len(SWEARS.findall(" ".join(lines)))
    if swearing == "strong" and said < 2:
        out.append("It sounds polite. " + " ".join(SWEARING["strong"]))
    elif swearing == "mild" and said < 1:
        out.append("It sounds polite. " + " ".join(SWEARING["mild"]))
    return out


def format_for(episode, setting="rotate"):
    return setting if setting in FORMATS else ORDER[(episode or 0) % len(ORDER)]
