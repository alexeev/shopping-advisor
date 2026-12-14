"""Mobile split air conditioner: the sixth category, and the second through R15.

The use case is a buyer in Munich on 2026-12-11 who wanted the best possible
cooling of a 38 m2 living room with a 15 m2 hall open to it over a three-metre
passage: enough cooling capacity first, as quiet as possible second, price
third, and an outdoor unit that stands on the balcony in summer only, its line
led through the door left ajar. Two class queries and a set of named-model
probes on Amazon.de returned the records this module was written against. A
shelf search for "mobile split klimaanlage" returns mostly something else, so
most of what the module does is decline:

1. **It has to be a mobile split unit**: an indoor and an outdoor unit joined
   by a refrigerant line, delivered filled and usable without a refrigeration
   engineer. Not a monoblock with an exhaust hose (which Amazon files as
   "Mobile Klimageraete" and vendors call "mobile Klimaanlage"), not a wall
   monoblock sold as needing no outdoor unit, not a fixed split system with a
   mounting kit (which Amazon files beside the mobile ones under "Split
   Klimageraete"), not an evaporative cooler, a fan or a heater, and not a
   window seal, a cover, a cleaner, a condensate pump or a mounting set. The
   title decides, positionally as in the categories before this one: an
   accessory or non-AC noun heading the title names the listing; "split" and
   a mobility word together name the class; "split" alone is a fixed system
   unless the vendor's own text calls the unit mobile or Amazon's attribute
   row files it as portable, either of which is read as unverified.
2. **What the vendor states.** An inverter compressor, use without
   installation, a line that can be led through a window or door gap, a line
   that separates at quick couplings, a heating function and the refrigerant
   R290 are the vendor's sentences quoted from the page, never verified
   properties. "No installation" in particular is the sentence a fixed
   quick-connect system also uses, which is why it is a claim and not the
   classifier.
3. **Price is the one ranked axis.** The buyer's first criterion was cooling
   capacity and the second was noise. Both are on the card and neither is
   ranked. The capacity is the vendor's stated figure, read from the
   attribute row, the title or the prose, with BTU/h converted to kW (an
   exact unit conversion, said in a note); nothing on the page confirms it,
   and Amazon's attribute rows carry placeholders ("1 Dezibel", "50 Kilowatt"
   on a condensate pump), so it stays unverified and a study cannot bound on
   it. The noise figure is shown with a caveat that matters more than the
   number: a page says "39 dB" without saying whether that is sound pressure
   at a distance or sound power, or at which fan step, and the manufacturers'
   datasheets show the difference is ten decibels and more on one unit.

What no page states, and this category does not invent: the cooling load of a
room, whether a unit reaches a set temperature in it, where the compressor
sits, the noise under load, and whether the line fits a given door.
"""

import re

from shopping_advisor.validation import (CategoryProfile, NOT_CLAIMED, TEXT,
                                       TRUSTED, UNVERIFIED, Evidence, Value,
                                       validate)

from .. import category as cat

KEY = 'mobile_split_ac'

# ---------------------------------------------------------------------------
# Classification
# ---------------------------------------------------------------------------

# An air conditioner by its own noun. "Klima" alone is not one: "Klimaanlagen-
# Reiniger" is a cleaner, and the accessory rule reads that before this.
AC_RE = re.compile(
    r'klima(?:anlagen?|ger[äa]te?s?)\b|raumklimager[äa]t|air[\s-]?conditioner'
    r'|portasplit|klimasplit|split-?ger[äa]t', re.I)

# The split construction. "PortaSplit" is a model name that states it.
SPLIT_RE = re.compile(r'\bsplit\b|split-|splitger[äa]t|splitausf[üu]hrung|portasplit|klimasplit', re.I)

# The words that say a split unit is the mobile kind. "lokales Raumklimagerät"
# is the trade's term for a unit that is placed, not installed.
MOBILE_RE = re.compile(
    r'\bmobil(?:e[srnm]?)?\b|\btragbar\w*|\bportab\w+|portasplit'
    r'|lokales?\s+(?:inverter[\s-]*)?raumklimager[äa]t', re.I)

# The same statement in the vendor's body text, for a title that says only
# "Split": the unit is called mobile or portable in so many words. "Ohne
# Installation" is deliberately absent -- a fixed quick-connect system says
# that too -- and so is a bare "mobil", which an app description also uses.
MOBILE_BODY_RE = re.compile(
    r'mobile[srn]?\s+(?:inverter[\s-]*)?split|split[\s-]*(?:klima(?:anlage|ger[äa]t)|ger[äa]t)\s+mobil'
    r'|mobile[srn]?\s+(?:klima(?:anlage|ger[äa]t)|raumklimager[äa]t)\s+in\s+split'
    r'|lokales?\s+(?:inverter[\s-]*)?raumklimager[äa]t|portable[srn]?\s+split', re.I)

# A monoblock: one housing indoors and an exhaust hose, or a wall unit sold as
# needing no outdoor unit. The vendor's own words, in the title.
MONOBLOCK_RE = re.compile(
    r'monoblock|abluftschlauch|ohne\s+au(?:ß|ss)en(?:ger[äa]t|einheit|teil)'
    r'|kein\s+au(?:ß|ss)en(?:ger[äa]t|einheit)', re.I)

# Not an air conditioner at all: evaporative coolers, fans, heaters,
# dehumidifiers. Positional -- heading the title, before any AC noun.
NOT_AC_RE = re.compile(
    r'luftk[üu]hler|luftkuehler|verdunstungsk[üu]hler|ventilator\w*|\bl[üu]fter\b|\w*l[üu]fter\b'
    r'|heizl[üu]fter|luftentfeuchter|luftreiniger', re.I)

# Accessories and consumables. An accessory noun before the first AC noun
# heads the title; after it, the noun is part of what the unit comes with
# ("Klimaanlage ... inkl. Fensterabdichtung"). A phrase naming the units an
# item is for -- "für mobile Klimageräte", "für Splitgeräte" -- decides the
# rest. "Klimaanlagen-Reiniger" and "Klimaanlagen-Montageset" are compounds
# whose head is the accessory, so the compound forms are listed whole.
ACCESSORY_RE = re.compile(
    r'fensterblende|fensterabdichtung|t[üu]rabdichtung|abdichtung\w*|hot\s*air\s*stop'
    r'|schutzh[üu]lle|abdeckhaube|\babdeckung\b|wetterschutz\w*'
    r'|\w*reiniger\b|reinigungs\w+|desinfektions\w+'
    r'|\w*montage-?set|montagematerial|installations-?set|\w*halterung|wandhalter\w*|wandkonsole|\bkonsole\b'
    r'|kondensatpumpe|kondensathebe\w+|kondensatschlauch|k[äa]ltemittelleitung\w*|kupferrohr\w*'
    r'|ersatzfilter|\bfilter-?set\b|fernbedienung\s+f[üu]r|\bersatzteil\w*|\bzubeh[öo]r\b', re.I)
FOR_UNITS_RE = re.compile(
    r'\bf[üu]r\s+(?:mobile\s+|alle\s+|die\s+)?(?:klima(?:anlagen|ger[äa]te)|split-?(?:ger[äa]te|klimaanlagen|anlagen))\b'
    r'|\bvon\s+klimaanlagen\b|kompatibel\s+mit|passend\s+f[üu]r', re.I)

# "Fensterdurchführung kompatibel mit Midea PortaSplit": whatever stands
# before the phrase is the item, and the air conditioner after it is the unit
# the item fits. The accessory list above cannot name every part a third party
# makes for a popular unit; the phrase can, as long as it comes before the
# first AC noun. After it -- "Klimaanlage ... kompatibel mit Alexa" -- it is a
# property of the unit. Added when the check set found two such listings
# accepted on the model name alone.
FITS_RE = re.compile(r'kompatibel\s+mit|passend\s+f[üu]r|passend\s+zu|geeignet\s+f[üu]r', re.I)

BODY_FIELDS = ('content.feature_bullets', 'content.description', 'raw_tables')

# Amazon's own attribute row for the form factor, for a title that says only
# "Split" and a text that never puts "mobil" beside "Split": a camper unit
# titled "Smarte Split Klimaanlage (für Wohnwagen Wohnmobil ... Mobilheim)" --
# where "Wohnmobil" and "Mobilheim" are no mobility word -- carried
# "Formfaktor: Tragbar" and was declined as a fixed system. Of the 21 fixed
# split systems collected for the study, none carries that value: they say
# "Split", "Mini-Split" or "Split Unit". The row is still Amazon's field and
# not the vendor's sentence, and it stands on a condensate pump and a wall
# monoblock too, which the rules above decline first; so it is read last and
# as unverified.
FORM_ROW_RE = re.compile(r'^formfaktor:\s*tragbar\b', re.I)
FORM_FIELDS = ('raw_tables',)


def classify(record):
    """Is this a mobile split air conditioner? Decided on the title, with a body fallback."""
    title = record.get('title') or ''
    if not title:
        return Value.unknown('the listing has no title to classify')
    evidence = [Evidence('title', title[:160])]
    head = AC_RE.search(title)

    accessory = ACCESSORY_RE.search(title)
    # "Klimaanlagen-Reiniger": the AC noun is the modifier of a compound whose
    # head is the accessory.
    compound = bool(accessory and head and head.end() <= accessory.start()
                    and title[head.end():accessory.start()].strip() in ('', '-'))
    if accessory and (head is None or accessory.start() <= head.start() or compound
                      or FOR_UNITS_RE.search(title)):
        return Value('other', TRUSTED, evidence=evidence,
                     notes=[f'an accessory or consumable for an air conditioner, not one: '
                            f'the title says "{accessory.group(0)}"'
                            + (' and names the units it is for'
                               if head and accessory.start() > head.start() and not compound
                               else '')])
    fits = FITS_RE.search(title)
    if fits and head and fits.start() < head.start():
        return Value('other', TRUSTED, evidence=evidence,
                     notes=[f'an accessory or part for an air conditioner, not one: the title '
                            f'says "{fits.group(0)}" before it names "{head.group(0)}"'])
    not_ac = NOT_AC_RE.search(title)
    if not_ac and (head is None or not_ac.start() < head.start()):
        return Value('other', TRUSTED, evidence=evidence,
                     notes=[f'not an air conditioner: "{not_ac.group(0)}" heads the title'
                            + (f', before "{head.group(0)}"' if head else '')])
    if head is None:
        return Value('other', TRUSTED, evidence=evidence,
                     notes=['the title names no air conditioner'])
    monoblock = MONOBLOCK_RE.search(title)
    if monoblock:
        return Value('other', TRUSTED, evidence=evidence,
                     notes=[f'a monoblock, not a split unit: the title says '
                            f'"{monoblock.group(0)}"'])
    split = SPLIT_RE.search(title)
    if split is None:
        return Value('other', TRUSTED, evidence=evidence,
                     notes=['an air conditioner whose title names no split construction: '
                            'a mobile unit that is not a split one is a monoblock with an '
                            'exhaust hose'])
    if MOBILE_RE.search(title):
        return Value(KEY, TRUSTED, evidence=evidence)

    from shopping_advisor.validation.evidence import search
    body = search(record, MOBILE_BODY_RE, limit=1, fields=BODY_FIELDS)
    if body:
        return Value(KEY, UNVERIFIED, evidence=evidence + body,
                     notes=['the title says "split" and no mobile design; the vendor\'s '
                            'own text calls the unit mobile, which is read as unverified'])
    row = search(record, FORM_ROW_RE, limit=1, fields=FORM_FIELDS)
    if row:
        return Value(KEY, UNVERIFIED, evidence=evidence + row,
                     notes=['the title says "split" and no mobile design; Amazon\'s '
                            'attribute row files the unit as portable, which is read as '
                            'unverified'])
    return Value('other', TRUSTED, evidence=evidence,
                 notes=['a split system whose title and text name no mobile design: read '
                        'as a system for fixed installation'])


# ---------------------------------------------------------------------------
# Claims: the vendor's own statements, quoted.
# ---------------------------------------------------------------------------

NOT_INVERTER = (r'kein\w*\s+(?:wechselrichter|inverter)|non[\s-]?inverter|ohne\s+inverter'
                r'|typ\s+des\s+wechselrichters:\s*(?:kein|nein|ohne)\w*')
NOT_HEATING = (r'kein\w*\s+heiz\w*|ohne\s+heiz\w*|nicht\s+(?:zum\s+)?heiz\w*'
               r'|k[üu]hlen\s*/\s*heizen:\s*nur\s+k[üu]hl\w*|heizen:\s*(?:nein|kein\w*)')

CLAIMS = (
    cat.Claim(
        'inverter', 'Inverter compressor',
        r'inverter|wechselrichter',
        why='a compressor that modulates can run below full power, which is '
            'how a unit sized for a hot day stays quiet on an ordinary one; '
            'the word says nothing about how far down it modulates'),
    cat.Claim(
        'no_installation', 'Use without installation stated',
        r'ohne\s+(?:feste\s+|aufwendige\s+)?installation|keine\s+(?:feste\s+)?installation'
        r'|kein\s+bohren|ohne\s+bohren|plug\s*(?:&|and|und|\'?n\'?)\s*play|steckerfertig'
        r'|betriebsfertig|ohne\s+(?:fachmann|k[äa]ltetechniker|klimatechniker|monteur|fachbetrieb)'
        r'|kein\w*\s+(?:k[äa]lte|klima)techniker|kein\s+wanddurchbruch'
        r'|schnellaufbau',
        why='the buyer sets the unit up each summer; the vendor\'s sentence, '
            'which a fixed quick-connect system also uses'),
    cat.Claim(
        'gap_routing', 'Line through a window or door gap stated',
        r'fensterspalt|t[üu]rspalt|angelehnt\w*\s+(?:fenster|t[üu]r\w*)|gekippt\w*\s+fenster'
        r'|durch\s+(?:das|ein|jedes)\s+(?:\w+\s+)?fenster|fensterdurchf[üu]hrung'
        r'|flache[rn]?\s+(?:k[äa]ltemittel)?(?:schlauch|leitung)',
        why='the buyer leads the line through a balcony door left ajar; '
            'whether a given line fits a given door is not on the page'),
    cat.Claim(
        'detachable_line', 'Line separable at quick couplings',
        r'schnellkupplung\w*|quick[\s-]?(?:coupling|connect)\w*|schnellverschl[üu]ss\w*'
        r'|trennbar\w*',
        why='a line that separates lets the two units be carried apart; a '
            'manufacturer may still reserve the separating for a specialist'),
    cat.Claim(
        'heating', 'Heating function',
        r'heizfunktion|heizen|heizleistung|heizbetrieb|w[äa]rmepumpe\w*|heizung',
        why='not asked for by the buyer this category was written for; shown '
            'because it separates otherwise similar units'),
    cat.Claim(
        'refrigerant_r290', 'Refrigerant R290',
        r'\br[\s-]?290\b|\bpropan\b',
        why='the refrigerant with the low global-warming potential; an '
            'unstated refrigerant is a gap, not R32'),
)

PROFILE = CategoryProfile(key=KEY, label='mobile split air conditioner',
                          nutrition_bands={}, price_band=None)


def _show_kw(value):
    return f'{value:.2f} kW'.replace('.00 kW', ' kW')


def _show_db(value):
    return f'{value:g} dB'


def _show_m(value):
    return f'{value:g} m'


AXES = (
    cat.Axis('price', 'Price', better='lower', comparative='cheaper to buy',
             tolerance=0.01),
    cat.Axis('cooling_capacity_kw', 'Stated cooling capacity', render=_show_kw,
             caveat='shown, not ranked and not boundable: the vendor\'s stated '
                    'nominal figure, BTU/h converted to kW, confirmed by nothing '
                    'on the page; more is not better past the room\'s load'),
    cat.Axis('sound_level_db', 'Stated noise level', render=_show_db,
             caveat='shown, not ranked: the page does not say whether this is '
                    'sound pressure at a distance or sound power, nor at which '
                    'fan step; a lowest-step figure is not the noise under load'),
    cat.Axis('line_length_m', 'Stated line length', render=_show_m,
             caveat='shown, not ranked: the total length the vendor states, '
                    'not the usable length between the two units'),
)

BTU_TO_KW = 0.00029307107

_NUM = r'(\d{1,3}(?:[.\s]\d{3})+|\d+(?:[.,]\d+)?)'
# A cooling capacity: a figure with its unit next to the word, either order.
CAPACITY_RE = re.compile(
    r'k[üu]hl(?:leistung|kapazit[äa]t)\D{0,25}?' + _NUM + r'\s*(kw|kilowatt|w|watt|btu|britische)\b'
    r'|' + _NUM + r'\s*(kw|kilowatt|btu)\b(?:\s*/\s*h)?[^.;|]{0,20}?k[üu]hl(?:leistung|kapazit[äa]t)',
    re.I)
# In a title the unit alone is enough: "12000 BTU", "3,5 kW".
CAPACITY_TITLE_RE = re.compile(_NUM + r'\s*(btu|kw)\b', re.I)
SOUND_RE = re.compile(
    r'(?:ger[äa]uschpegel|l[äa]rm|lautst[äa]rke|schalldruck\w*|schallleistung\w*|ger[äa]uscharm\w*|leise\w*|nur)'
    r'\D{0,30}?(\d{2}(?:[.,]\d)?)\s*(?:db|dezibel)'
    r'|(\d{2}(?:[.,]\d)?)\s*(?:db(?:\s*\(a\))?|dezibel)', re.I)
LINE_RE = re.compile(
    r'(\d(?:[.,]\d{1,2})?)\s*(?:m|meter)\b\s*(?:lange[rn]?\s+)?'
    r'(?:anschluss|verbindungs|k[äa]ltemittel)(?:leitung|schlauch|rohr)'
    r'|(?:anschluss|verbindungs|k[äa]ltemittel)?(?:leitung|schlauch|rohr)(?:l[äa]nge)?\D{0,25}?'
    r'(\d(?:[.,]\d{1,2})?)\s*(?:m|meter)\b', re.I)

TEXT_FIELDS = ('title', 'raw_tables', 'content.feature_bullets', 'content.description',
               'content.aplus')


def _number(text):
    """A German-format number from vendor text: "12.000" is 12000, "3,5" is 3.5."""
    text = text.strip().replace(' ', '')
    if ',' in text:
        text = text.replace('.', '').replace(',', '.')
    elif text.count('.') >= 1 and all(len(part) == 3 for part in text.split('.')[1:]):
        text = text.replace('.', '')
    try:
        return float(text)
    except ValueError:
        return None


def _kilowatts(amount, unit):
    """(kW, note) for a stated capacity, or (None, '') outside what a room unit is."""
    unit = unit.lower()
    if unit.startswith(('btu', 'brit')):
        kilowatts, note = amount * BTU_TO_KW, f'stated as {amount:g} BTU/h, converted at 0.2931 W per BTU/h'
    elif unit in ('w', 'watt'):
        kilowatts, note = amount / 1000.0, f'stated as {amount:g} W'
    else:
        kilowatts, note = amount, 'stated in kW'
    if not 0.5 <= kilowatts <= 12.0:
        return None, ''
    return round(kilowatts, 2), note


def _capacity_statements(validated):
    """Every cooling capacity the page states, as (kW, note, evidence), in source order."""
    found = []
    for pattern, fields in ((CAPACITY_RE, TEXT_FIELDS), (CAPACITY_TITLE_RE, ('title',))):
        for hit in validated.search(pattern, limit=6, fields=fields):
            match = pattern.search(hit.quote)
            if not match:
                continue
            groups = [group for group in match.groups() if group]
            amount = _number(groups[0])
            if amount is None:
                continue
            kilowatts, note = _kilowatts(amount, groups[1])
            if kilowatts is not None:
                found.append((kilowatts, note, hit))
    return found


def cooling_capacity(validated):
    """The cooling capacity the vendor states, in kW. Never trusted here.

    The first statement in source order is the value. A second statement on
    the same page that differs by more than a tenth is named in a note -- the
    page contradicts itself, and the card says so without choosing.
    """
    found = _capacity_statements(validated)
    if not found:
        return Value.unknown('no cooling capacity stated with a unit')
    kilowatts, note, hit = found[0]
    notes = [note + '; the vendor\'s figure, confirmed by nothing on the page']
    evidence = [hit]
    for other, other_note, other_hit in found[1:]:
        if abs(other - kilowatts) > 0.1 * max(other, kilowatts):
            notes.append(f'the page also states {other:g} kW ({other_note}): it '
                         f'contradicts itself, and neither figure is chosen over the other')
            evidence.append(other_hit)
            break
    return Value(kilowatts, UNVERIFIED, 'kW', evidence, notes=notes, source=TEXT)


def sound_level(validated):
    """A noise figure the vendor states, with no quantity or fan step attached."""
    for hit in validated.search(SOUND_RE, limit=3, fields=TEXT_FIELDS):
        match = SOUND_RE.search(hit.quote)
        if match:
            amount = _number(next(group for group in match.groups() if group))
            if amount is not None and 15 <= amount <= 80:
                return Value(amount, UNVERIFIED, 'dB', [hit],
                             notes=['the vendor\'s figure; the page does not say which '
                                    'quantity or which fan step'], source=TEXT)
    return Value.unknown('no noise figure stated')


def line_length(validated):
    for hit in validated.search(LINE_RE, limit=3, fields=TEXT_FIELDS):
        match = LINE_RE.search(hit.quote)
        if match:
            amount = _number(next(group for group in match.groups() if group))
            if amount is not None and 0.5 <= amount <= 10:
                return Value(amount, UNVERIFIED, 'm', [hit], source=TEXT)
    return Value.unknown('no line length stated')


EXCLUSIONS = {'inverter': NOT_INVERTER, 'heating': NOT_HEATING}


def stated(validated, claim, exclude=None):
    return validated.search(claim.pattern, limit=2, fields=claim.fields,
                            scope='page', affirmative=True, exclude=exclude)


def claims(validated):
    """Every criterion, each with the vendor's own sentence or an explicit gap."""
    result = {}
    for claim in CLAIMS:
        hits = stated(validated, claim, EXCLUSIONS.get(claim.key))
        if hits:
            result[claim.key] = Value(True, TRUSTED, evidence=hits, source=TEXT)
        else:
            result[claim.key] = Value(
                False, NOT_CLAIMED,
                notes=[f'{claim.label}: not stated anywhere on the page. That '
                       f'is not the same as it being untrue.'])
    return result


def evaluate(record):
    """One mobile-split evidence card, or a classification-only card."""
    classification = classify(record)
    validated = validate(record, PROFILE)
    if classification.value != KEY:
        return cat.card(record, validated, CATEGORY, classification,
                        axes={}, claims={})
    found = claims(validated)
    axes = {'price': validated.price,
            'cooling_capacity_kw': cooling_capacity(validated),
            'sound_level_db': sound_level(validated),
            'line_length_m': line_length(validated)}
    return cat.card(record, validated, CATEGORY, classification, axes, found)


# What this capability has earned (R16): one study, one buyer, one shelf --
# two class queries and three named-model probes on Amazon.de on 2026-12-11,
# in December, when the shelf is thin and half the listings ship in months.
# Written through R15: the adaptation record the study binds holds the patch,
# its checks inside the execution boundary, its review and its adoption. It
# is a task experiment; promotion needs a distinct subsequent use.
LIFECYCLE = cat.Lifecycle(
    state=cat.EXPERIMENT,
    decision='retained',
    decided='2026-12-11',
    maintainer='repository maintainer',
    applicability=cat.Applicability(
        marketplaces=('www.amazon.de',),
        accepts='Mobile split air conditioners sold as such on Amazon.de: the '
                'title names an air conditioner, a split construction and a '
                'mobile design ("mobil", "tragbar", "lokales Raumklimagerät", '
                'PortaSplit). A title that says only "split" is accepted from a '
                'body text that calls the unit mobile, or from Amazon\'s attribute '
                'row "Formfaktor: Tragbar", as unverified.',
        declines=(
            cat.Decline('window seals, covers, cleaners, condensate pumps and '
                        'mounting sets returned for air-conditioner queries',
                        ('B09KY8MWSP', 'B074T19RVP', 'B0FMH5BQSW', 'B0BYJL8QV7',
                         'B087D6GJBC')),
            cat.Decline('fans, a fan heater and an evaporative cooler',
                        ('B0D3FVM7DK', 'B0FD2FR4TT', 'B0GSV3V2SK', 'B0F1YDZRGR')),
            cat.Decline('monoblocks: mobile units with an exhaust hose, which '
                        'vendors call "mobile Klimaanlage", and a wall monoblock '
                        'sold as needing no outdoor unit',
                        ('B093FCJ4R4', 'B0D17TXVY3', 'B096TDRP4G', 'B0C6Q7WM2X',
                         'B08P3PVGQ5', 'B0BPZHKY25', 'B0H25Z6TZ3', 'B0H25PJ2JM')),
            cat.Decline('split systems for fixed installation, filed by Amazon '
                        'in the same node as the mobile ones',
                        ('B09VPZSY9C', 'B08YGYLZDG', 'B0H7VHKW9P', 'B0H2HK4P6S',
                         'B0FMK1ZL8C', 'B0H2BDXCZC', 'B0D2LG6HG7', 'B0GN3G8MZ1')),
        ),
        not_established=(
            'a distinct subsequent use: one study, one buyer, one off-season '
            'shelf on 2026-12-11; the named-model records were supplied from a '
            'source the buyer attached, not discovered (selection bias)',
            'classifier accuracy beyond the committed titles; a fixed '
            'quick-connect system whose vendor calls it mobile in the body '
            'text would be accepted as unverified',
            'any trusted cooling capacity: the figure is the vendor\'s, read '
            'from an attribute row or prose, confirmed by nothing on the page, '
            'and so a study cannot bound or rank on it',
            'any ordering by noise: pages state a decibel figure without the '
            'quantity (sound pressure at a distance or sound power) or the fan '
            'step, and one unit\'s own datasheet spans ten decibels between them',
            'the cooling load of a room, where the compressor sits, and '
            'whether a line fits a given door: on no product page',
        )),
    evidence=('tests/cases/mobile_split_ac_v1.jsonl.gz',
              'tests/test_mobile_split_ac.py'),
    milestones=('r15--controlled-task-driven-capability-adaptation',
                'r11--category-synthesis-as-a-default-step'),
    # No architectural review has looked at this category yet. The review on
    # record is the R15 adaptation review of the day it was written.
    reviewed='2026-12-11',
    review='r15--controlled-task-driven-capability-adaptation',
    method_version=2,
)


CATEGORY = cat.register(cat.Category(
    key=KEY,
    label='mobile split air conditioner',
    profile=PROFILE,
    axes=AXES,
    claims=CLAIMS,
    evaluate=evaluate,
    default_axis='price',
    lifecycle=LIFECYCLE,
    blurb='Ranked by listed price, cheaper first, among listings the vendor '
          'sells as mobile split air conditioners and not as monoblocks with '
          'an exhaust hose, fixed split systems, coolers, fans or accessories. '
          'An inverter, use without installation, a line through a window or '
          'door gap, a separable line, heating and R290 are the vendor\'s '
          'statements quoted from the page; the stated cooling capacity, '
          'noise figure and line length are shown, unverified, and ranked on '
          'by nobody.',
))
