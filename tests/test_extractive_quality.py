import unittest
from app.generation.extractive import extract_answer


class ExtractiveQualityTest(unittest.TestCase):
    def test_relevant_excerpt_with_entity_in_heading(self):
        chunks=[{'text':'Device Orion 7 > Memory\n\nMemory options. 2 GB or 4 GB of RAM.'}]
        result=extract_answer('What RAM options does Orion 7 have?',chunks)
        self.assertEqual(result['outcome'],'partial')
        self.assertIn('2 GB or 4 GB of RAM',result['answer']);self.assertIn('[1]',result['answer'])

    def test_table_header_and_qualification_remain_with_row(self):
        chunks=[{'text':'Devices > Power supply\n\nModel | Recommended voltage | Power supply\nOrion 7 | 5 V at 3 A | 15 W USB-C'}]
        result=extract_answer('What power supply does Orion 7 need?',chunks)
        self.assertEqual(result['outcome'],'partial');self.assertIn('Model | Recommended voltage | Power supply',result['answer'])
        self.assertIn('5 V at 3 A',result['answer'])

    def test_topic_near_miss_abstains(self):
        chunks=[{'text':'Device Orion 7 > Storage\n\nOrion 7 has 64 GB of storage.'}]
        self.assertEqual(extract_answer('What is the Orion 7 storage warranty duration?',chunks)['outcome'],'abstain')

    def test_example_does_not_establish_default(self):
        chunks=[{'text':'Network > DHCP\n\nExample: DHCP lease time was 12 hours.'}]
        self.assertEqual(extract_answer('What is the default DHCP lease time?',chunks)['outcome'],'abstain')

    def test_does_not_borrow_a_similar_models_facts(self):
        chunks=[{'text':'Modules > Orion 7S\n\nOrion 7S (OR7S) is a module.\n\nMemory options. 1 GB of RAM.\n\nUnlike OR7, this has a different form.'}]
        self.assertEqual(extract_answer('What RAM does OR7 have?',chunks)['outcome'],'abstain')

    def test_preserves_qualification_with_fact(self):
        chunks=[{'text':'Orion 7 > Power\n\nOrion 7 is a device.\n\nWhen using battery mode, power is limited to 5 W.'}]
        result=extract_answer('What is the battery mode power limit for Orion 7?',chunks)
        self.assertEqual(result['outcome'],'partial');self.assertIn('When using battery mode',result['answer'])

    def test_does_not_infer_unmentioned_requested_attribute(self):
        chunks=[{'text':'Orion 7 > Power\n\nOrion 7 uses a 5 V supply.'}]
        self.assertEqual(extract_answer('What is the Orion 7 power supply ripple?',chunks)['outcome'],'abstain')

    def test_heading_default_does_not_turn_example_into_default(self):
        chunks=[{'text':'Network > Default settings\n\nFor example, DHCP lease time is 12 hours.'}]
        self.assertEqual(extract_answer('What is the default DHCP lease time?',chunks)['outcome'],'abstain')

    def test_model_number_must_match_exactly(self):
        chunks=[{'text':'Orion 70 > RAM\n\nOrion 70 has 8 GB of RAM.'}]
        self.assertEqual(extract_answer('What RAM does Orion 7 have?',chunks)['outcome'],'abstain')

    def test_table_keeps_official_qualification_when_explicitly_stated(self):
        chunks=[{'text':'Devices > Power\n\nWe recommend an official charger.\n\nModel | Recommended charger\nOrion 7 | 15 W charger'}]
        result=extract_answer('What official charger for Orion 7?',chunks)
        self.assertEqual(result['outcome'],'partial')
        self.assertIn('We recommend an official charger.',result['answer'])
        self.assertIn('Model | Recommended charger',result['answer'])

    def test_unrelated_official_context_does_not_support_a_table(self):
        chunks=[{'text':'Devices > Power\n\nWe recommend an official sensor.\n\nModel | Charger\nOrion 7 | 15 W charger'}]
        self.assertEqual(extract_answer('What official charger for Orion 7?',chunks)['outcome'],'abstain')

    def test_does_not_drop_requested_qualification(self):
        chunks=[{'text':'Orion 7 > Voltage\n\nOrion 7 input voltage is 5 V.'}]
        self.assertEqual(extract_answer('What is the maximum output voltage for Orion 7?',chunks)['outcome'],'abstain')
