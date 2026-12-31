#!/usr/bin/env python3
"""Generate structured lookup pages from sourced MeowWise data.

- One page per breed under _src/breeds/ (facts only from _src/breeds.html table + its sources).
- One "is X toxic to cats" page per plant/food entry under _src/blog/ (facts only from gen_toxic ENTRIES).

Run: python3 _tools/gen_lookup_pages.py && python3 _build.py
Does not invent numbers, symptoms or risk levels beyond the source strings already in those files.
"""
from __future__ import annotations

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_src")
sys.path.insert(0, os.path.join(ROOT, "_tools"))
import gen_toxic as tox  # noqa: E402

TODAY = "2026-12-31"

BREED_SOURCES = [
    ("Cornell Feline Health Center: Hypertrophic Cardiomyopathy",
     "https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/hypertrophic-cardiomyopathy"),
    ("UC Davis Veterinary Genetics Laboratory: Polycystic Kidney Disease (PKD1)",
     "https://vgl.ucdavis.edu/test/pkd1-cat"),
    ("UC Davis Veterinary Genetics Laboratory: PK Deficiency",
     "https://vgl.ucdavis.edu/test/pk-deficiency-cat"),
    ("UC Davis Veterinary Genetics Laboratory: Progressive Retinal Atrophy (PRA rdAc)",
     "https://vgl.ucdavis.edu/test/pra-rdac"),
    ("UC Davis Veterinary Genetics Laboratory: Progressive Retinal Atrophy (PRA rdy)",
     "https://vgl.ucdavis.edu/test/pra-rdy"),
    ("UC Davis Veterinary Genetics Laboratory: Burmese Hypokalemia",
     "https://vgl.ucdavis.edu/test/burmese-hypokalemia"),
    ("UC Davis Veterinary Genetics Laboratory: Scottish Fold",
     "https://vgl.ucdavis.edu/test/scottish-fold"),
    ("International Cat Care: Scottish Fold osteochondrodysplasia",
     "https://icatcare.org/articles/scottish-fold-osteochondrodysplasia"),
]

# Parsed from the breeds hub table only (coat / traits / inherited conditions columns).
BREEDS = [
    ("mixed-breed", "Domestic shorthair and longhair (mixed breed)", "Any length, any color",
     "Mixed ancestry, so looks and temperament vary from cat to cat.",
     "No routine breed screening. UC Davis lists its PK deficiency test as appropriate for domestic shorthairs and longhairs. Ask your vet to check the heart and kidneys at routine visits."),
    ("persian", "Persian", "Long and dense",
     "Flat face in many lines; the long coat needs daily combing to prevent mats.",
     "PKD1 (DNA test; commonly seen in Persians and cats with Persian ancestry). Cornell lists Persians among breeds where HCM is more prevalent."),
    ("exotic-shorthair", "Exotic Shorthair", "Short and dense",
     "Persian type face and body with a short coat.",
     "PKD1 (UC Davis lists it among Persian derived breeds)."),
    ("british-shorthair", "British Shorthair", "Short and dense",
     "Stocky build and round face.",
     "PKD1 (Persian derived list). HCM is more prevalent in the breed (Cornell)."),
    ("maine-coon", "Maine Coon", "Long and shaggy",
     "One of the largest domestic breeds.",
     "HCM, including a DNA test for the MYBPC3 A31P variant. Also PK deficiency and PKD1 tests."),
    ("ragdoll", "Ragdoll", "Semi long, pointed",
     "Large cat with a pointed coat and blue eyes.",
     "HCM, including a DNA test for the MYBPC3 R820W variant. Also PKD1 and PRA rdAc tests."),
    ("siamese", "Siamese", "Short, pointed",
     "Slim build; darker color on the face, ears, legs and tail.",
     "PRA rdAc, an inherited late onset blindness (DNA test)."),
    ("abyssinian", "Abyssinian", "Short, ticked",
     "Each hair has bands of color, giving a ticked look.",
     "PRA rdAc (late onset blindness), PRA rdy (early onset blindness, also in Somalis) and PK deficiency (DNA tests)."),
    ("bengal", "Bengal", "Short, spotted or marbled",
     "Developed from crosses with the Asian leopard cat.",
     "HCM is more prevalent (Cornell). PK deficiency and PRA rdAc tests."),
    ("burmese", "Burmese", "Short and glossy",
     "Compact, muscular build.",
     "Burmese hypokalemia, which causes episodes of muscle weakness, often in the neck (DNA test)."),
    ("scottish-fold", "Scottish Fold", "Short or long",
     "Folded ears caused by a mutation that affects cartilage everywhere in the body.",
     "Osteochondrodysplasia: painful bone and joint disease. Any cat with folded ears carries the mutation, and two copies cause more severe disease. International Cat Care considers breeding these cats unethical."),
    ("sphynx", "Sphynx", "Hairless",
     "Little or no coat, so needs a warm home.",
     "HCM is more prevalent (Cornell). Burmese hypokalemia test is listed for the breed."),
    ("norwegian-forest-cat", "Norwegian Forest Cat", "Long double coat",
     "Large, sturdy cat built for a cold climate.",
     "HCM is more prevalent (Cornell). PK deficiency test."),
    ("siberian", "Siberian", "Long and dense",
     "Large, sturdy cat with a thick coat.",
     "HCM is more prevalent (Cornell). PKD1 and PK deficiency tests."),
    ("devon-rex", "Devon Rex", "Short and wavy",
     "Curly coat and large ears.",
     "PKD1, Burmese hypokalemia and PRA rdAc tests are listed for the breed."),
]

# Plant and food items only (skip multi-product household / oil bundles that are not a single entity query).
TOXIC_PAGE_ANCHORS = {
    "true-lilies", "daylily", "lily-of-the-valley", "peace-lily", "calla-lily",
    "tulip", "daffodil", "hyacinth", "iris", "chrysanthemum", "amaryllis", "hydrangea",
    "golden-pothos", "philodendron", "dieffenbachia", "snake-plant", "aloe", "jade-plant",
    "kalanchoe", "english-ivy", "cyclamen", "poinsettia", "spider-plant", "boston-fern",
    "african-violet", "areca-palm", "sago-palm", "foxglove", "oleander", "azalea",
    "holly", "mistletoe", "catnip", "onion-garlic", "chocolate-caffeine", "grapes-raisins",
    "xylitol", "alcohol-dough", "milk",
}

ANSWER = {
    tox.E: "Yes. This item is listed as an emergency risk for cats.",
    tox.T: "Yes. This item is listed as toxic to cats.",
    tox.M: "It can cause problems. Sources list it as a caution for cats.",
    tox.N: "The ASPCA lists this item as non toxic to cats.",
}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def short_name(full: str) -> str:
    return re.split(r"[:,(]", full, 1)[0].strip()


def slug_question(anchor: str, name: str) -> str:
    base = short_name(name)
    # Prefer common query forms for a few foods.
    special = {
        "chocolate-caffeine": "chocolate",
        "onion-garlic": "onion, garlic or chives",
        "grapes-raisins": "grapes or raisins",
        "alcohol-dough": "alcohol or raw yeast dough",
        "true-lilies": "true lilies",
        "golden-pothos": "golden pothos",
        "lily-of-the-valley": "lily of the valley",
        "peace-lily": "peace lily",
        "calla-lily": "calla lily",
        "snake-plant": "snake plant",
        "jade-plant": "jade plant",
        "english-ivy": "English ivy",
        "sago-palm": "sago palm",
        "areca-palm": "areca palm",
        "african-violet": "African violet",
        "boston-fern": "Boston fern",
        "spider-plant": "spider plant",
    }
    noun = special.get(anchor, base.lower())
    return f"Is {noun} toxic to cats?"


def write(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def breed_page(slug: str, name: str, coat: str, traits: str, health: str) -> str:
    title = f"{name}: Coat, Traits and Health Risks | MeowWise"
    if len(title) > 70:
        title = f"{name} Lookup | MeowWise"
    desc = f"{name} cat lookup: coat, what stands out, and inherited conditions to ask a breeder about, from Cornell and UC Davis sources."
    if len(desc) > 155:
        desc = desc[:152].rsplit(" ", 1)[0] + "…"
    src_lines = "\n".join(f"source: {lab} | {url}" for lab, url in BREED_SOURCES)
    others = " · ".join(
        f'<a href="/breeds/{s}.html">{n.split("(")[0].strip()}</a>'
        for s, n, *_ in BREEDS if s != slug
    )
    return f'''title: {title}
description: {desc}
h1: {name}
label: {name}
type: article
group: breed-lookup
related: breeds.html, kittens.html, health.html, blog/how-often-should-a-cat-see-the-vet.html, blog/why-are-orange-cats-usually-male.html
{src_lines}
published: {TODAY}
updated: {TODAY}
---
<p class="lead"><b>{esc(name)} lookup.</b> Facts below come from the MeowWise breed health checklist, which cites Cornell Feline Health Center and the UC Davis Veterinary Genetics Laboratory. This page is general education, not a diagnosis or a substitute for veterinary advice.</p>
<p class="meta">Part of the <a href="/breeds.html">cat breeds compared</a> hub.</p>
<section class="card" id="facts"><h2>{esc(name)} at a glance</h2>
<div class="tablewrap"><table>
<thead><tr><th>Field</th><th>Detail</th></tr></thead>
<tbody>
<tr><th scope="row">Breed</th><td>{esc(name)}</td></tr>
<tr><th scope="row">Coat</th><td>{esc(coat)}</td></tr>
<tr><th scope="row">What stands out</th><td>{esc(traits)}</td></tr>
<tr><th scope="row">Inherited conditions to ask about</th><td>{esc(health)}</td></tr>
</tbody></table></div>
<p class="note">"Test listed for the breed" on the hub means UC Davis considers a variant relevant to that breed, not that every cat of the breed has it. Breed lists change as research grows.</p>
</section>
<section class="card"><h2>What to do next</h2>
<ul>
<li>Compare this breed with others on the <a href="/breeds.html">breeds hub</a>.</li>
<li>Ask a breeder the <a href="/breeds.html#breeder-questions">DNA test and heart screening questions</a> listed there.</li>
<li>Plan routine care with the <a href="/kittens.html">kitten guide</a> and <a href="/blog/how-often-should-a-cat-see-the-vet.html">how often a cat should see the vet</a>.</li>
</ul>
</section>
<section class="card"><h2>Other breed lookups</h2><p class="jump">{others}</p></section>
'''


def toxic_page(entry) -> str:
    anchor, name, aka, group, level, explanation, src_keys = entry
    q = slug_question(anchor, name)
    file_slug = {
        "true-lilies": "are-lilies-poisonous-to-cats",  # keep ranking URL; generator skips writing this
        "chocolate-caffeine": "is-chocolate-toxic-to-cats",
        "onion-garlic": "is-onion-garlic-toxic-to-cats",
        "grapes-raisins": "is-grapes-toxic-to-cats",
        "alcohol-dough": "is-alcohol-toxic-to-cats",
        "lily-of-the-valley": "is-lily-of-the-valley-toxic-to-cats",
        "peace-lily": "is-peace-lily-toxic-to-cats",
        "calla-lily": "is-calla-lily-toxic-to-cats",
        "golden-pothos": "is-golden-pothos-toxic-to-cats",
        "snake-plant": "is-snake-plant-toxic-to-cats",
        "jade-plant": "is-jade-plant-toxic-to-cats",
        "english-ivy": "is-english-ivy-toxic-to-cats",
        "sago-palm": "is-sago-palm-toxic-to-cats",
        "areca-palm": "is-areca-palm-toxic-to-cats",
        "african-violet": "is-african-violet-toxic-to-cats",
        "boston-fern": "is-boston-fern-toxic-to-cats",
        "spider-plant": "is-spider-plant-toxic-to-cats",
    }.get(anchor, f"is-{anchor}-toxic-to-cats")

    answer = ANSWER[level]
    noun = short_name(name)
    title = f"{q[0].upper() + q[1:]} Risk Level and Sources | MeowWise"
    if len(title) > 70:
        title = f"{q[0].upper() + q[1:]} | MeowWise"
    desc = f"{answer} Risk: {level}. Sourced to ASPCA poison control and veterinary references. Call a vet if exposed."
    if len(desc) > 155:
        desc = desc[:152].rsplit(" ", 1)[0] + "…"

    src_lines = []
    for k in src_keys:
        lab, url = tox.S[k] if isinstance(k, str) else k
        src_lines.append(f"source: {lab} | {url}")
    # Always include the ASPCA plant list hub when plant groups apply
    if group in ("Cut flowers", "Houseplants", "Garden plants") and not any("aspca.org" in (tox.S[k][1] if isinstance(k, str) else k[1]) for k in src_keys):
        src_lines.append(
            "source: ASPCA Animal Poison Control: Toxic and non toxic plants | https://www.aspca.org/pet-care/animal-poison-control/toxic-and-non-toxic-plants"
        )

    aka_row = f"<tr><th scope=\"row\">Also known as</th><td>{esc(aka)}</td></tr>\n" if aka else ""
    call = tox.CALL if level != tox.N else ""
    related = "toxic-to-cats.html, health.html, nutrition.html, care.html, blog/are-lilies-poisonous-to-cats.html"

    body = f'''title: {title}
description: {desc}
h1: {q[0].upper() + q[1:]}
label: {q[0].upper() + q[1:]}
type: blog
vetbox: yes
related: {related}
{chr(10).join(src_lines)}
published: {TODAY}
updated: {TODAY}
---
<p class="lead"><b>{esc(answer)}</b> {call}{esc(explanation)}</p>
<p class="meta">Lookup page for a single item. Full searchable list: <a href="/toxic-to-cats.html#{anchor}">{esc(noun)} in the toxic checker</a>. Educational only; not a substitute for veterinary care.</p>
<section class="card" id="facts"><h2>{esc(noun)} toxicity facts</h2>
<div class="tablewrap"><table>
<thead><tr><th>Field</th><th>Detail</th></tr></thead>
<tbody>
<tr><th scope="row">Item</th><td>{esc(name)}</td></tr>
{aka_row}<tr><th scope="row">Category</th><td>{esc(group)}</td></tr>
<tr><th scope="row">Risk level</th><td><b>{esc(level)}</b></td></tr>
<tr><th scope="row">What sources say</th><td>{call}{esc(explanation)}</td></tr>
<tr><th scope="row">Reviewed</th><td>{tox.REVIEWED_H} (checker entry)</td></tr>
</tbody></table></div>
<p class="note">Risk levels match the MeowWise toxic checker: <b>Emergency</b> (potentially fatal), <b>Toxic</b>, <b>Caution</b>, or <b>Non toxic</b> (ASPCA non toxic list). An item missing from the checker is not necessarily safe.</p>
</section>
<section class="card"><h2>If your cat may have been exposed</h2>
<ol>
<li>Call your veterinarian or an emergency clinic now.</li>
<li>In the US you can also call ASPCA Animal Poison Control at (888) 426-4435 or Pet Poison Helpline at (855) 764-7661 (both may charge a fee).</li>
<li>Keep the plant, packaging or a photo to show the clinic. Do not make the cat vomit unless a vet tells you to.</li>
</ol>
<p>See also <a href="/disclaimer.html">our veterinary disclaimer</a> and the full <a href="/toxic-to-cats.html">plants and household toxicity checker</a>.</p>
</section>
'''
    return file_slug, body


def main() -> None:
    breed_dir = os.path.join(SRC, "breeds")
    os.makedirs(breed_dir, exist_ok=True)
    for slug, name, coat, traits, health in BREEDS:
        write(os.path.join(breed_dir, f"{slug}.html"), breed_page(slug, name, coat, traits, health))
    print(f"wrote {len(BREEDS)} breed lookup pages")

    blog_dir = os.path.join(SRC, "blog")
    n = 0
    for entry in tox.ENTRIES:
        if entry[0] not in TOXIC_PAGE_ANCHORS:
            continue
        if entry[0] == "true-lilies":
            # Keep ranking /blog/are-lilies-poisonous-to-cats.html as the lily URL.
            continue
        file_slug, body = toxic_page(entry)
        write(os.path.join(blog_dir, f"{file_slug}.html"), body)
        n += 1
    print(f"wrote {n} toxic lookup pages")


if __name__ == "__main__":
    main()
