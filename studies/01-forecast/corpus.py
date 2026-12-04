"""Bind released MATCH acts to their spoken turns, without exporting raw data."""
from collections import Counter, defaultdict
import hashlib
import re
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile


SHA = "89cba3064aaa5126095e03ddbf669c21d9e0cd64619bf5abf5fcb290235feab4"
NS = "{http://nite.sourceforge.net/}"
KEY = NS + "id"
ACCEPT = {
    "confirm_pos",
    "confirmimplicit_pos",
    "accept_info",
    "accept_info_null",
    "accept_info_null_prevprovided",
    "accept_info_prevprovided",
    "accept_info_yes",
    "accept_info_yes_prevprovided",
    "yes_answer",
}
REPAIR = {
    "correct_info",
    "correct_info_no",
    "correctblock_info",
    "signal_misunderstanding",
    "repeat_info_misunderstanding",
    "confirm_neg",
    "reject_info",
    "reject_info_no",
    "reject_info_null",
    "no_answer",
}
CLARIFY = {"request_info"}
STRICT = {"correct_info", "correct_info_no", "correctblock_info"}


def xml(z, path):
    data = z.read(path)
    if b"<!ENTITY" in data.upper():
        raise ValueError("entity not allowed")
    return ET.fromstring(data)


def index(elems):
    return {e.attrib[KEY]: i for i, e in enumerate(elems)}


def span(link, ids):
    keys = re.findall(r"id\(([^)]+)\)", link.split("#", 1)[-1])
    assert 1 <= len(keys) <= 2
    first, last = ids[keys[0]], ids[keys[-1]]
    assert first <= last
    return range(first, last + 1)


def refs(node, tag):
    return [x.attrib["href"] for x in node if x.tag == NS + tag and "href" in x.attrib]


def load(archive):
    archive = Path(archive)
    with archive.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != SHA:
            raise ValueError("Expected the pinned MATCH release")
    counts = Counter()
    rows = []
    users = set()
    with ZipFile(archive) as z:
        prefix = "MATCHcorpus/"
        ontology = xml(z, prefix + "ontologies/speech_act_types.xml")
        speech = {
            e.attrib[KEY]: e.attrib["name"]
            for e in ontology.iter()
            if KEY in e.attrib and "name" in e.attrib
        }
        meta = {}
        for n in z.namelist():
            if "/corpusResources/" in n and n.endswith(".xml"):
                for e in xml(z, n).iter("interaction"):
                    d = e.attrib
                    if all(k in d for k in ("observation", "participant")):
                        meta[d["observation"]] = d
        for n in z.namelist():
            if not n.endswith(".turns.xml"):
                continue
            counts["released_sessions"] += 1
            session = Path(n).name.removesuffix(".turns.xml")
            try:
                metadata = meta[session]
                local = {}
                mapped = {}
                for r in ("P", "W"):
                    w = list(xml(z, f"{prefix}transcript/{session}.{r}.words.xml"))
                    wi = index(w)
                    seg = list(
                        xml(z, f"{prefix}transcript/{session}.{r}.segments.xml").iter(
                            "segment"
                        )
                    )
                    si = index(seg)
                    segments = [
                        {i for link in refs(e, "child") for i in span(link, wi)}
                        for e in seg
                    ]
                    per_word = defaultdict(set)
                    for act in xml(
                        z, f"{prefix}dialogueActs/{session}.{r}.dialog-act.xml"
                    ).iter("dact"):
                        typ = [
                            p.attrib["href"]
                            for p in act
                            if p.tag == NS + "pointer"
                            and p.attrib.get("role") == "SpeechAct_type"
                        ]
                        if len(typ) != 1:
                            counts["acts_without_one_speech_type"] += 1
                            continue
                        ids = re.findall(r"id\(([^)]+)\)", typ[0].split("#", 1)[-1])
                        if len(ids) != 1 or ids[0] not in speech:
                            counts["unmapped_speech_ids"] += 1
                            continue
                        for link in refs(act, "child"):
                            for i in span(link, wi):
                                per_word[i].add(speech[ids[0]])
                    local[r] = (w, segments, si, per_word)
                fills = defaultdict(list)
                layer = f"{prefix}informationState/{session}.information-state.xml"
                try:
                    state_file = xml(z, layer)
                except (ET.ParseError, KeyError):
                    state_file = ET.Element("empty")
                for f in state_file.iter("fill"):
                    name, value = f.attrib.get("name"), f.attrib.get("value")
                    if not name or not value or not value.strip():
                        continue
                    for link in refs(f, "pointer"):
                        indexes = (
                            span(link, local["P"][2])
                            if ".P.segments.xml#" in link
                            else []
                        )
                        for idx in indexes:
                            fills[idx].append((name, value))
                for turn in xml(z, n).iter("turn"):
                    role = turn.attrib["agent"]
                    w, segments, si, per_word = local[role]
                    turn_segments = {
                        j for href in refs(turn, "child") for j in span(href, si)
                    }
                    positions = sorted({p for j in turn_segments for p in segments[j]})
                    text = " ".join(
                        (w[i].text or "").strip()
                        for i in positions
                        if (w[i].text or "").strip()
                    )
                    text = re.sub(r"\s+([?!.;,])", r"\1", text)
                    tags = set().union(*(per_word[i] for i in positions))
                    state = (
                        sorted({pair for j in turn_segments for pair in fills[j]})
                        if role == "P"
                        else []
                    )
                    mapped[turn.attrib[KEY]] = (role, text, tags, state)
            except (ET.ParseError, KeyError, AssertionError) as error:
                counts["excluded_" + type(error).__name__] += 1
                continue
            users.add(metadata["participant"])
            counts["linked_sessions"] += 1
            ordered = list(mapped.values())
            for at in range(1, len(ordered)):
                role, text, tags, state = ordered[at]
                previous_role, question, previous_tags, _ = ordered[at - 1]
                if role != "P" or previous_role != "W" or not text or not question:
                    continue
                counts["adjacent_visible_user_turns"] += 1
                if not tags:
                    counts["excluded_unlabelled_target"] += 1
                    continue
                actions = [bool(tags & cls) for cls in (ACCEPT, REPAIR, CLARIFY)]
                if sum(actions) > 1:
                    counts["mixed_action_retained_as_other"] += 1
                y = actions.index(True) if sum(actions) == 1 else 3
                counts[
                    [
                        "accept_or_confirm",
                        "reject_or_repair",
                        "request_help_or_clarification",
                        "other_or_mixed",
                    ][y]
                ] += 1
                counts["strict_correction"] += bool(tags & STRICT)
                history_state = defaultdict(set)
                for previous in ordered[:at]:
                    for k, v in previous[3]:
                        history_state[k].add(v)
                counts["strict_with_released_updated_slot"] += bool(
                    tags & STRICT
                ) and bool(state)
                counts["strict_with_one_updated_slot"] += (
                    bool(tags & STRICT) and len(state) == 1
                )
                counts["strict_with_previously_updated_same_slot"] += bool(
                    tags & STRICT
                ) and any(k in history_state for k, _ in state)
                rows.append(
                    dict(
                        session=session,
                        group=metadata["participant"],
                        question=question,
                        history=[
                            {"role": "user" if r == "P" else "assistant", "content": t}
                            for r, t, _, _ in ordered[max(0, at - 7) : at]
                            if t
                        ],
                        wizard_acts=sorted(previous_tags),
                        reference_reply=text,
                        target_slots=state,
                        y=y,
                        strict="strict_correction" if tags & STRICT else None,
                    )
                )
    counts["participant_groups"] = len(users)
    return rows, counts
