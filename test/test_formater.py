import json
import unittest
import xml.etree.ElementTree as ET

from hello_world import formater


class TestFormater(unittest.TestCase):
    def test_plain(self):
        r = formater.get_formatted("Msg", "Imie", formater.PLAIN)
        self.assertEqual("Imie Msg", r)

    def test_plain_uppercase(self):
        r = formater.get_formatted("Msg", "Imie", formater.PLAIN_UP)
        self.assertEqual("IMIE MSG", r)

    def test_plain_lowercase(self):
        r = formater.get_formatted("Msg", "Imie", formater.PLAIN_LO)
        self.assertEqual("imie msg", r)

    def test_json_escapes_quotes(self):
        r = formater.get_formatted('a "b"', "Imie", formater.JSON)
        self.assertEqual({"imie": "Imie", "msg": 'a "b"'}, json.loads(r))

    def test_xml_escapes_tags(self):
        r = formater.get_formatted("Msg", "<x>&", formater.XML)
        self.assertEqual("<x>&", ET.fromstring(r).find("name").text)

    def test_unsupported_format(self):
        self.assertEqual("", formater.get_formatted("Msg", "Imie", "abc"))
