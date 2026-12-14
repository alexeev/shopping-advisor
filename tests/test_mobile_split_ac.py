"""Tests for the mobile split air conditioner category -- the sixth, and the second through R15.

Two jobs, as for the categories before it. The category's own rules: a
positional title classifier that tells a mobile split unit from a monoblock
with an exhaust hose, a fixed split system, a cooler, a fan and an accessory;
six vendor statements; price as the one ranked axis, with the stated cooling
capacity, noise figure and line length shown, unverified and never ranked.
And the contract: the price on a card is the very object :func:`validate`
produced, the module names no status for a measured value it did not read
from prose, and it imports no rule.

The cases are the unique records of the two collections of the study this
category was written inside (2026-12-11), merged on ASIN, first occurrence
kept. The classifier was written against the 32 records of the two class
queries. The 24 records the named-model probes added were then run once as
a check, and the check failed on two of them: a window feed-through and a
drip tray "kompatibel mit Midea PortaSplit" were accepted on the model name.
One positional rule was added for them, so those 24 are development records
now too: nothing here is an independent validation of the classifier.

Method version 2 added one record and one rule the same day. The study's
third collection returned a camper unit, the MEDION P502, whose title says
"Split" and no mobility word; the classifier declined it as a fixed system.
Amazon's attribute row "Formfaktor: Tragbar" now accepts such a listing as
unverified. The other 32 new records of that collection are not in the set.
"""

import gzip
import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from shopping_advisor.analysis.categories.mobile_split_ac import (  # noqa: E402
    CATEGORY, KEY, classify, evaluate)
from shopping_advisor.validation import (  # noqa: E402
    NOT_CLAIMED, TEXT, TRUSTED, UNKNOWN, UNVERIFIED)

HERE = pathlib.Path(__file__).resolve().parent
CASES = HERE / 'cases' / 'mobile_split_ac_v1.jsonl.gz'
MODULE = (HERE.parent / 'shopping_advisor' / 'analysis' / 'categories' / 'mobile_split_ac.py')


def load_cases():
    with gzip.open(CASES, 'rt', encoding='utf-8') as handle:
        return {record['asin']: record for record in map(json.loads, handle)}


def record(**overrides):
    base = {
        'asin': 'B000000000', 'title': 'Testmarke Mobile Split-Klimaanlage',
        'brand': 'Test', 'product_url': 'https://www.amazon.de/dp/B000000000',
        'search_query': 'mobile split klimaanlage', 'breadcrumbs': [],
        'price': {'amount': 999.0, 'currency': 'EUR'}, 'unit_price': {},
        'package': {}, 'raw_tables': {},
        'content': {'feature_bullets': [], 'description': '',
                    'important_information': [], 'aplus': {}},
        'food': {'ingredients': {}, 'allergens': [], 'nutrition': {}},
    }
    base.update(overrides)
    return base


def content(*bullets, description=''):
    return {'feature_bullets': list(bullets), 'description': description,
            'important_information': [], 'aplus': {}}


class Classification(unittest.TestCase):
    def assertOther(self, title, phrase, **kw):
        value = classify(record(title=title, **kw))
        self.assertEqual((value.value, value.status), ('other', TRUSTED), title)
        self.assertIn(phrase, value.notes[0])

    def test_a_split_unit_the_title_calls_mobile_is_a_mobile_split(self):
        for title in ('Mobiles Split Klimagerät TROTEC PAC-S 3510 SH. Leise, Heizfunktion & WLAN',
                      'Mobile Split Klimaanlage Klimagerät mit WiFi 12.000BTU',
                      'REMKO RKL 495 DC - lokales Raumklimagerät - Split-Ausführung, für ca. 120m³',
                      'Klimagerät, 1 m, tragbar, Split-Typ, mobile Klimaanlage, 5000BTU',
                      'Midea PortaSplit Klimaanlage 12000 BTU'):
            with self.subTest(title=title):
                value = classify(record(title=title))
                self.assertEqual((value.value, value.status), (KEY, TRUSTED))

    def test_a_mobile_air_conditioner_that_names_no_split_is_a_monoblock(self):
        self.assertOther('De\'Longhi Pinguino - Mobiles Klimagerät für Räume bis 27m² (80m³)',
                         'no split construction')
        self.assertOther('Cecotec Klimaanlage Mobil ForceClima 7100, 7.000 BTU, 780 W',
                         'no split construction')
        self.assertOther('Midea Mobiles Klimagerät Silent Cool 26 Pro WF, 3-in-1 Klimaanlage '
                         'mit Abluftschlauch', 'monoblock')
        self.assertOther('EVOLAR EVO-M1200CH Wandklimaanlage Monoblock ohne Außeneinheit, 3.5 kW',
                         'monoblock')

    def test_a_split_system_nobody_calls_mobile_is_for_fixed_installation(self):
        self.assertOther('Kältebringer® Split Klimaanlage 12000 BTU 3,5 kW R32 Kältemittel',
                         'fixed installation')
        self.assertOther('TCL BreezeIN AI Klimaanlage A++ 12000 BTU Split-Klimagerät',
                         'fixed installation')
        # "Ohne Installation" is what a quick-connect system says too: it is a
        # claim, and it does not make a split system mobile.
        self.assertOther('Split Klimaanlage 12000 BTU Quick Connect', 'fixed installation',
                         content=content('Montage ohne Kältetechniker, ohne Installation durch '
                                         'einen Fachbetrieb', 'Steuerung mobil per App'))

    def test_a_title_that_says_only_split_is_accepted_from_the_body_as_unverified(self):
        value = classify(record(
            title='Unicraft Split-Klimaanlage PAC S 3500 H – 430 × 320 × 730 mm',
            content=content(description='Unicraft Mobiles Split-Klimagerät PAC S 3500 H')))
        self.assertEqual((value.value, value.status), (KEY, UNVERIFIED))
        self.assertTrue(any(e.field.startswith('content.') for e in value.evidence))

    def test_a_split_title_with_a_portable_form_factor_row_is_accepted_as_unverified(self):
        # The camper unit a later collection of the same study returned: no
        # mobility word in the title ("Wohnmobil" and "Mobilheim" are none),
        # none beside "Split" in the text, and Amazon's row says portable.
        title = ('MEDION P502 Smarte Split Klimaanlage (für Wohnwagen Wohnmobil Camping Boot '
                 'Bus Camper Caravan Mobilheim, inkl. Montagekit, 5000 BTU)')
        value = classify(record(title=title, raw_tables={'Montageart': 'Split',
                                                         'Formfaktor': 'Tragbar'}))
        self.assertEqual((value.value, value.status), (KEY, UNVERIFIED))
        self.assertIn('attribute row', value.notes[0])
        self.assertTrue(any(e.field == 'raw_tables.Formfaktor' for e in value.evidence))

    def test_the_form_factor_row_decides_nothing_else(self):
        # The fixed systems' own values, and a row that only mentions the word.
        for row in ({'Formfaktor': 'Mini-Split'}, {'Formfaktor': 'Split'},
                    {'Formfaktor': 'Split Unit'}, {'Besonderes Merkmal': 'Tragbar'},
                    {'Formfaktor': 'Nicht tragbar'}):
            self.assertOther('Marke Split Klimaanlage 12000 BTU Quick Connect',
                             'fixed installation', raw_tables=row)
        # A monoblock and an accessory carry the row too and stay what they are.
        self.assertOther('Marke Klimagerät Heizen & Kühlen ohne Außeneinheit Split-Alternative',
                         'monoblock', raw_tables={'Formfaktor': 'Tragbar'})
        self.assertOther('Kondensatpumpe für Split-Klimaanlagen', 'accessory',
                         raw_tables={'Formfaktor': 'Tragbar'})

    def test_a_cooler_a_fan_or_a_heater_heading_the_title_is_not_an_air_conditioner(self):
        self.assertOther('Midea MCF23XRB Sensicool Luftkuehler, 7L Tank, Touch-Display, Blau',
                         'not an air conditioner')
        self.assertOther('2-in-1 Heizlüfter & Turmventilator – Kühlen & Heizen, Klimaanlagenersatz',
                         'not an air conditioner')
        self.assertOther('Rohrlüfter 100mm Regelbar, 310 m³/h', 'not an air conditioner')
        self.assertOther('Standregal aus Holz', 'names no air conditioner')
        value = classify(record(title='Mobile Split-Klimaanlage mit leisem Ventilator'))
        self.assertEqual(value.value, KEY, 'a fan after the class is the unit\'s own')

    def test_an_accessory_noun_heading_the_title_or_naming_the_units_it_fits_is_an_accessory(self):
        self.assertOther('TROTEC PAC Rollladen-Fensterblende - Optimale Fensterabdichtung für '
                         'mobile Klimageräte', 'accessory')
        self.assertOther('EE300 - Tank-Kondensatpumpe / Kondensathebeanlage für Klimaanlagen',
                         'accessory')
        self.assertOther('Nordicare Klimaanlagen-Reiniger Spray 500ml', 'accessory')
        self.assertOther('Black panda - Klimaanlagen-Montageset für Splitgeräte bis 3,5 kW',
                         'accessory')
        self.assertOther('Halterung für mobile Split-Klimaanlage Midea PortaSplit', 'accessory')
        value = classify(record(title='Mobile Split-Klimaanlage 12000 BTU inkl. Fensterabdichtung '
                                      'und Halterung'))
        self.assertEqual(value.value, KEY, 'what a unit comes with, after the class, is the unit\'s')

    def test_a_part_that_names_the_unit_it_fits_is_not_the_unit(self):
        # The two listings the check set found accepted on the model name: no
        # noun in the accessory list, and "PortaSplit" states split and mobile.
        self.assertOther('Fensterdurchführung kompatibel mit Midea PortaSplit, weißer Adapter '
                         'für Montageplatten mit 2 Klemmen', 'accessory or part')
        self.assertOther('Kondenswasser-Auffangschale kompatibel mit Midea PortaSplit Klimaanlage',
                         'accessory or part')
        self.assertOther('Wetterdach passend für mobile Split-Klimaanlage', 'accessory')
        value = classify(record(title='Midea PortaSplit Klimaanlage 12000 BTU, kompatibel mit Alexa'))
        self.assertEqual(value.value, KEY, 'after the class, compatibility is the unit\'s property')

    def test_a_listing_with_no_title_is_unclassified_not_excluded(self):
        self.assertEqual(classify(record(title='')).status, UNKNOWN)


class Claims(unittest.TestCase):
    def claims(self, *bullets, description='', tables=None):
        card = evaluate(record(content=content(*bullets, description=description),
                               raw_tables=tables or {}))
        return card['claims']

    def test_an_inverter_is_stated_and_amazons_no_inverter_row_is_not(self):
        found = self.claims(tables={'Typ des Wechselrichters': 'Hat Wechselrichter'})['inverter']
        self.assertEqual((found.value, found.status, found.source), (True, TRUSTED, TEXT))
        self.assertEqual(self.claims('Die Inverter-Technik sorgt für höchsten Komfort')['inverter'].value,
                         True)
        for tables in ({'Typ des Wechselrichters': 'Kein Wechselrichter'},
                       {'Typ des Wechselrichters': 'Nein'}):
            with self.subTest(tables=tables):
                self.assertEqual(self.claims(tables=tables)['inverter'].status, NOT_CLAIMED)

    def test_no_installation_is_the_vendors_sentence(self):
        for text in ('OHNE AUFWENDIGE INSTALLATION – einfach aufstellen',
                     'keine Installation durch einen Klimatechniker erforderlich!',
                     'Kein Bohren erforderlich', 'Plug & Play',
                     'Kein Wanddurchbruch und kein Kältetechniker für die Grundinstallation erforderlich'):
            with self.subTest(text=text):
                self.assertEqual(self.claims(text)['no_installation'].value, True)
        self.assertEqual(self.claims('Installation durch Fachpersonal')['no_installation'].status,
                         NOT_CLAIMED)

    def test_a_separable_line_and_a_line_through_a_gap_are_two_statements(self):
        found = self.claims('Kältemittelleitung, Gesamtlänge 3 m, trennbar durch Quick-Coupling-System')
        self.assertEqual(found['detachable_line'].value, True)
        self.assertEqual(found['gap_routing'].status, NOT_CLAIMED)
        found = self.claims('Flacher Kältemittelschlauch nur 2,7 cm – passt durch den Fensterspalt')
        self.assertEqual(found['gap_routing'].value, True)
        self.assertEqual(found['detachable_line'].status, NOT_CLAIMED)

    def test_heating_is_stated_and_a_cooling_only_row_is_not(self):
        self.assertEqual(self.claims('Angenehme Kühlung und zusätzliche Heizfunktion')['heating'].value, True)
        self.assertEqual(self.claims(tables={'Besonderes Merkmal': 'Heizung & Kühlfunktion'})['heating'].value,
                         True)
        for text in ('Kühlen/Heizen: Nur Kühlen.', 'Nur-Kühl-Klimaanlage (Kühlung, Ventilator)',
                     'kein Heizen'):
            with self.subTest(text=text):
                self.assertEqual(self.claims(description=text)['heating'].status, NOT_CLAIMED)

    def test_r290_is_stated_and_an_unstated_refrigerant_is_a_gap(self):
        self.assertEqual(self.claims(tables={'Kältemittel': 'R290 (Propane, GWP 3)'})['refrigerant_r290'].value,
                         True)
        self.assertEqual(self.claims(tables={'Kältemittel': 'R-32'})['refrigerant_r290'].status,
                         NOT_CLAIMED)

    def test_an_unstated_criterion_is_not_claimed_rather_than_false(self):
        card = evaluate(record(content=content('Ein leises Gerät')))
        for key, value in card['claims'].items():
            with self.subTest(key=key):
                self.assertEqual((value.value, value.status), (False, NOT_CLAIMED))
                self.assertIn('not the same as it being untrue', value.notes[0])


class Axes(unittest.TestCase):
    def axes(self, *bullets, title='Testmarke Mobile Split-Klimaanlage', tables=None, description=''):
        return evaluate(record(title=title, raw_tables=tables or {},
                               content=content(*bullets, description=description)))['axes']

    def test_a_capacity_is_read_in_kilowatts_and_btu_is_converted(self):
        axes = self.axes(tables={'Kühlleistung': '4,3 Kilowatt'})
        self.assertEqual((axes['cooling_capacity_kw'].value, axes['cooling_capacity_kw'].unit,
                          axes['cooling_capacity_kw'].status), (4.3, 'kW', UNVERIFIED))
        btu = self.axes(tables={'Kühlleistung': '12000 Britische Wärmeeinheiten (BTU)'})
        self.assertEqual(btu['cooling_capacity_kw'].value, 3.52)
        self.assertIn('12000 BTU/h', btu['cooling_capacity_kw'].notes[0])
        watts = self.axes('Mit einer Kühlleistung von ca. 2.050 W und einem Luftdurchsatz von 240 m³/h')
        self.assertEqual(watts['cooling_capacity_kw'].value, 2.05)
        title = self.axes(title='Mobile Split Klimaanlage Klimagerät mit WiFi 12.000BTU')
        self.assertEqual(title['cooling_capacity_kw'].value, 3.52)

    def test_a_capacity_is_never_trusted_and_a_room_size_is_not_one(self):
        axes = self.axes(tables={'Kühlleistung': '3,5 Kilowatt'}, title='Mobile Split-Klimaanlage 3,5 kW')
        self.assertEqual(axes['cooling_capacity_kw'].status, UNVERIFIED)
        self.assertFalse(axes['cooling_capacity_kw'].usable)
        room = self.axes(title='Mobile Split-Klimaanlage | Kühlleistung max. 24 m³ | für 42 m²')
        self.assertEqual(room['cooling_capacity_kw'].status, UNKNOWN)

    def test_a_placeholder_row_is_not_a_capacity_or_a_noise_figure(self):
        # Amazon's attribute rows carry placeholders: "50 Kilowatt" on a
        # condensate pump, "1 Dezibel" on a camper unit.
        axes = self.axes(tables={'Kühlleistung': '50 Kilowatt', 'Geräuschpegel': '1 Dezibel'})
        self.assertEqual(axes['cooling_capacity_kw'].status, UNKNOWN)
        self.assertEqual(axes['sound_level_db'].status, UNKNOWN)

    def test_a_page_that_states_two_capacities_says_so_and_chooses_neither(self):
        axes = self.axes(title='Split Klimaanlage AC4201 | Mobiles Klimagerät mit 4200 BTU',
                         tables={'Kühlleistung': '3500 Britische Wärmeeinheiten (BTU)'})
        value = axes['cooling_capacity_kw']
        self.assertEqual((value.value, value.status), (1.03, UNVERIFIED))
        self.assertTrue(any('contradicts itself' in note for note in value.notes))
        self.assertEqual(len(value.evidence), 2)

    def test_a_noise_figure_is_shown_with_its_quote_and_no_quantity(self):
        axes = self.axes('arbeitet das Innengerät mit einem Schalldruckpegel von 51 dB(A).',
                         tables={'Geräuschpegel': '59 Dezibel'})
        self.assertEqual((axes['sound_level_db'].value, axes['sound_level_db'].unit,
                          axes['sound_level_db'].status), (51.0, 'dB', UNVERIFIED))
        self.assertIn('Schalldruckpegel', axes['sound_level_db'].evidence[0].quote)
        self.assertEqual(self.axes('Ein leises Gerät')['sound_level_db'].status, UNKNOWN)

    def test_a_line_length_is_the_stated_total(self):
        axes = self.axes('Kältemittelleitung, Gesamtlänge 3 m, trennbar durch Quick-Coupling-System')
        self.assertEqual((axes['line_length_m'].value, axes['line_length_m'].unit), (3.0, 'm'))
        axes = self.axes(title='Mobile Split-Klimaanlage, Klimagerät Für Wohnmobile, 3 M Anschlussleitung')
        self.assertEqual(axes['line_length_m'].value, 3.0)
        self.assertEqual(self.axes('Länge 2 m')['line_length_m'].status, UNKNOWN)

    def test_only_price_has_a_ranking_direction(self):
        for key in ('cooling_capacity_kw', 'sound_level_db', 'line_length_m'):
            with self.subTest(axis=key):
                self.assertEqual(CATEGORY.axis(key).better, '')
                self.assertTrue(CATEGORY.axis(key).caveat)
        self.assertEqual(CATEGORY.default_axis, 'price')
        self.assertEqual(CATEGORY.axis('price').better, 'lower')


class ContractUse(unittest.TestCase):
    """The criterion R2 finished against, asserted on the sixth category."""

    def setUp(self):
        self.cases = load_cases()
        self.card = evaluate(self.cases['B07YZ5ZMSP'])   # REMKO RKL 495 DC

    def test_the_price_is_the_validation_layers_value(self):
        self.assertIs(self.card['axes']['price'], self.card['validated'].price)

    ALLOWED = {'CategoryProfile', 'Validated', 'Value', 'Evidence', 'validate',
               'search', 'TRUSTED', 'DISPUTED', 'UNVERIFIED', 'UNKNOWN',
               'NOT_CLAIMED', 'STRUCTURED', 'ATTRIBUTES', 'TEXT', 'PUBLISHED',
               'DERIVED', 'CONTRACT_VERSION'}

    def imported_from_validation(self):
        import ast
        tree = ast.parse(MODULE.read_text(encoding='utf-8'))
        names = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and 'validation' in (node.module or ''):
                names.update(alias.name for alias in node.names)
            if isinstance(node, ast.Import):
                names.update(alias.name for alias in node.names if 'validation' in alias.name)
        return names

    def test_the_category_imports_the_contract_and_no_rule(self):
        self.assertTrue(self.imported_from_validation() <= self.ALLOWED,
                        self.imported_from_validation() - self.ALLOWED)

    def test_the_category_never_disputes_or_promotes_a_measured_value(self):
        source = MODULE.read_text(encoding='utf-8')
        self.assertNotIn('.dispute(', source)
        self.assertNotIn('status = TRUSTED', source)
        for key in ('cooling_capacity_kw', 'sound_level_db', 'line_length_m'):
            for card in map(evaluate, self.cases.values()):
                if card['category'].value == KEY:
                    self.assertIn(card['axes'][key].status, (UNVERIFIED, UNKNOWN))

    def test_its_profile_carries_no_bands(self):
        self.assertEqual(CATEGORY.profile.nutrition_bands, {})
        self.assertIsNone(CATEGORY.profile.price_band)

    def test_the_lifecycle_is_an_experiment_that_says_what_it_does_not_establish(self):
        lifecycle = CATEGORY.lifecycle
        self.assertEqual((lifecycle.state, lifecycle.decision), ('experiment', 'retained'))
        self.assertTrue(any('trusted cooling capacity' in item
                            for item in lifecycle.applicability.not_established))
        self.assertTrue(any('ordering by noise' in item
                            for item in lifecycle.applicability.not_established))
        self.assertIn('r15--controlled-task-driven-capability-adaptation', lifecycle.milestones)


class RealCases(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.records = load_cases()
        cls.cards = {asin: evaluate(rec) for asin, rec in cls.records.items()}

    # Written from the titles before the module ran over them: the 32 records
    # of the two class queries are the development set.
    MOBILE_SPLITS = ('B0HTT2HTH6', 'B0H8LSF4VW', 'B07YZ5ZMSP', 'B0CFX77HNS', 'B0GZ4WM9BW',
                     'B0GSFNHGCN')
    UNVERIFIED_MOBILE_SPLITS = ('B0HQ6VCWFF',)
    # Added with method version 2, from the third collection of the same study:
    # the camper unit the classifier had declined as a fixed system, accepted
    # from Amazon's form-factor row. Taken into the set after the rule was
    # written for it, so it is a development record like the rest.
    UNVERIFIED_FROM_THE_ROW = ('B0D4VGJ566',)
    ACCESSORIES = ('B09KY8MWSP', 'B074T19RVP', 'B0FMH5BQSW', 'B0BYJL8QV7', 'B087D6GJBC')
    NOT_AIR_CONDITIONERS = ('B0D3FVM7DK', 'B0FD2FR4TT', 'B0GSV3V2SK', 'B0F1YDZRGR')
    MONOBLOCKS = ('B093FCJ4R4', 'B0D17TXVY3', 'B096TDRP4G', 'B0C6Q7WM2X', 'B08P3PVGQ5',
                  'B0BPZHKY25', 'B0H25Z6TZ3', 'B0H25PJ2JM')
    FIXED_SPLITS = ('B09VPZSY9C', 'B08YGYLZDG', 'B0H7VHKW9P', 'B0H2HK4P6S', 'B0FMK1ZL8C',
                    'B0H2BDXCZC', 'B0D2LG6HG7', 'B0GN3G8MZ1')
    # The records the named-model probes added. Expected from their titles
    # before the module ran over them; run once, two failed (B0HQ7CTPMG,
    # B0HN83QGH3), and the rule that fixed them makes this a development set.
    # Not one of them is a mobile split unit: the Midea PortaSplit and the Argo
    # Ulisse 13 DCI the probes asked for were not on the shelf that day, and
    # the searches returned their accessories, fixed split systems, monoblocks,
    # heaters, fans and two suitcases instead.
    CHECK = {asin: ('other', TRUSTED) for asin in (
        # accessories that name the unit they fit
        'B0DBW6R17N', 'B0HQ7CTPMG', 'B0H94GYHP9', 'B0HN83QGH3', 'B0HR1PMK79', 'B0HFT1QLX4',
        'B0HFRQGWRJ', 'B0HFRQY7RF', 'B0HFD5JSC4', 'B0HFCNXGYG', 'B0HFCWF6VQ', 'B0HFCYSJR5',
        'B019H9FT28',
        # heaters, fans and luggage
        'B0CCYMBNQD', 'B0FW5M1D4H', 'B0DQY23GFB', 'B004G6K2ZM', 'B0G8WNPZ62', 'B0BMMBJHDH',
        # monoblocks and fixed systems: REMKO RKL 355 Eco, KWT 240 DC, SKW 351 DC, Kältebringer
        'B0F2GKBP25', 'B07QC2X2TM', 'B0863X91GZ', 'B0GN3D847L', 'B0GN3CZH12')}

    DEVELOPMENT = (MOBILE_SPLITS + UNVERIFIED_MOBILE_SPLITS + ACCESSORIES
                   + NOT_AIR_CONDITIONERS + MONOBLOCKS + FIXED_SPLITS)

    def test_the_case_set_is_complete(self):
        self.assertEqual(set(self.DEVELOPMENT) | set(self.CHECK) | set(self.UNVERIFIED_FROM_THE_ROW),
                         set(self.records))
        self.assertEqual(len(self.records), 57)
        self.assertEqual(len(self.DEVELOPMENT), 32)
        self.assertEqual(len(set(self.DEVELOPMENT)), 32)
        self.assertFalse(set(self.DEVELOPMENT) & set(self.CHECK))

    def test_classification_holds_on_the_real_titles(self):
        for asin in self.MOBILE_SPLITS:
            with self.subTest(asin=asin, expect='mobile split'):
                self.assertEqual((self.cards[asin]['category'].value, self.cards[asin]['category'].status),
                                 (KEY, TRUSTED))
        for asin in self.UNVERIFIED_MOBILE_SPLITS:
            with self.subTest(asin=asin, expect='mobile split, from the body'):
                self.assertEqual((self.cards[asin]['category'].value, self.cards[asin]['category'].status),
                                 (KEY, UNVERIFIED))
        for asin in self.UNVERIFIED_FROM_THE_ROW:
            with self.subTest(asin=asin, expect='mobile split, from the form-factor row'):
                value = self.cards[asin]['category']
                self.assertEqual((value.value, value.status), (KEY, UNVERIFIED))
                self.assertTrue(any(e.field == 'raw_tables.Formfaktor' for e in value.evidence))
        for group in (self.ACCESSORIES, self.NOT_AIR_CONDITIONERS, self.MONOBLOCKS, self.FIXED_SPLITS):
            for asin in group:
                with self.subTest(asin=asin, expect='other'):
                    self.assertEqual((self.cards[asin]['category'].value,
                                      self.cards[asin]['category'].status), ('other', TRUSTED))

    def test_each_decline_gives_the_reason_of_its_class(self):
        for group, phrase in ((self.ACCESSORIES, 'accessory'),
                              (self.NOT_AIR_CONDITIONERS, 'not an air conditioner'),
                              (self.FIXED_SPLITS, 'fixed installation')):
            for asin in group:
                with self.subTest(asin=asin):
                    self.assertIn(phrase, self.cards[asin]['category'].notes[0])
        for asin in self.MONOBLOCKS:
            with self.subTest(asin=asin):
                note = self.cards[asin]['category'].notes[0]
                self.assertTrue('monoblock' in note)

    def test_the_probe_records_classify_as_expected(self):
        for asin, expected in self.CHECK.items():
            with self.subTest(asin=asin):
                value = self.cards[asin]['category']
                self.assertEqual((value.value, value.status), expected)

    def test_every_declared_decline_is_proven_by_a_case(self):
        cited = {asin for decline in CATEGORY.lifecycle.applicability.declines for asin in decline.asins}
        self.assertEqual(cited, set(self.ACCESSORIES) | set(self.NOT_AIR_CONDITIONERS)
                         | set(self.MONOBLOCKS) | set(self.FIXED_SPLITS))

    def test_the_stated_capacities_on_the_real_pages(self):
        expected = {'B07YZ5ZMSP': 4.3, 'B0GSFNHGCN': 3.52, 'B0HQ6VCWFF': 3.5, 'B0HTT2HTH6': 2.05,
                    'B0H8LSF4VW': 1.47, 'B0CFX77HNS': 1.03}
        for asin, kilowatts in expected.items():
            with self.subTest(asin=asin):
                value = self.cards[asin]['axes']['cooling_capacity_kw']
                self.assertEqual((value.value, value.unit, value.status), (kilowatts, 'kW', UNVERIFIED))
        # The Trotec listing states no cooling capacity with a unit anywhere:
        # its "Kapazität" row reads "3,5 Tonnen" and its wattage row "3500 Watt".
        self.assertEqual(self.cards['B0GZ4WM9BW']['axes']['cooling_capacity_kw'].status, UNKNOWN)
        # The Eurom page says 4200 BTU in its title and 3500 BTU in its row.
        eurom = self.cards['B0CFX77HNS']['axes']['cooling_capacity_kw']
        self.assertTrue(any('contradicts itself' in note for note in eurom.notes))

    def test_the_noise_row_is_whatever_the_vendor_filed_and_is_shown_as_that(self):
        # REMKO's row is its outdoor sound power (62 dB in its EU fiche), the
        # Trotec bullet an indoor sound pressure: one axis, two quantities,
        # which is why nothing ranks on it.
        self.assertEqual(self.cards['B07YZ5ZMSP']['axes']['sound_level_db'].value, 62.0)
        self.assertEqual(self.cards['B0GZ4WM9BW']['axes']['sound_level_db'].value, 51.0)
        self.assertEqual(self.cards['B0HTT2HTH6']['axes']['sound_level_db'].status, UNKNOWN)

    INVERTER = ('B07YZ5ZMSP', 'B0GZ4WM9BW')
    SEPARABLE_LINE = ('B07YZ5ZMSP',)

    def test_the_inverter_and_the_separable_line_are_stated_where_the_page_states_them(self):
        development = [asin for asin in self.DEVELOPMENT if self.cards[asin]['category'].value == KEY]
        for key, expected in (('inverter', self.INVERTER), ('detachable_line', self.SEPARABLE_LINE)):
            stated = [asin for asin in development if self.cards[asin]['claims'][key].value]
            with self.subTest(claim=key):
                self.assertEqual(sorted(stated), sorted(expected))
        # "Typ des Wechselrichters: Kein Wechselrichter" is a statement of absence.
        for asin in ('B0GSFNHGCN', 'B0HQ6VCWFF', 'B0CFX77HNS'):
            with self.subTest(asin=asin):
                self.assertEqual(self.cards[asin]['claims']['inverter'].status, NOT_CLAIMED)


if __name__ == '__main__':
    unittest.main()
