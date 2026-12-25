import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import study


class StudyTest(unittest.TestCase):
    def setUp(self):
        self.row = dict(
            verse_key="2:45", arabic="a", english="Seek help through patience."
        )

    def response(self, name, **args):
        if name == "fetch_grounding_rules":
            return {"grounding_nonce": "sample"}
        if name in ("fetch_tafsir", "fetch_translation"):
            self.assertEqual(args.get("grounding_nonce"), "sample")
        return {
            "fetch_translation": {"verses": [self.row]},
            "fetch_tafsir": dict(
                verse_key="2:45",
                tafseer_al_kauthar={"content": "Sample"},
                translation_jawadi="Test",
            ),
            "fetch_word_morphology": {
                "words": [
                    dict(
                        position=2,
                        text_uthmani="word",
                        translation="sample",
                        root="root",
                    )
                ]
            },
            "fetch_word_concordance": {"results": [{"ayah_key": "2:153"}]},
            "interactive_study": {"page_number": 7, "verses": [{"ayah_key": "2:46"}]},
            "fetch_quran_metadata": {
                "ayah": {"ayah_key": "2:45", "ayah_key_start": "2:45"}
            },
            "search_verses": {"matches": [self.row]},
        }.get(name, {})

    def test_integrations(self):
        with patch.object(study, "Client") as client, patch.object(
            study, "get", side_effect=AssertionError("unexpected external lookup")
        ):
            client.return_value.tool.side_effect = self.response
            for q, mode in [
                ("2:45", "tafsir"),
                ("patience", "tafsir"),
                ("Urdu 2:45", "urdu"),
                ("Word 2 in 2:45", "words"),
                ("Page 7", "page"),
            ]:
                row = study.study(q, generate=False)["results"][0]
                self.assertEqual(
                    (row["surah"], row["ayah"], row["arabic"], row["mode"]),
                    (2, 45, "a", mode),
                )
                self.assertEqual(row["sections"][0]["text"], "Sample")
                if mode == "words":
                    self.assertEqual(row["related"], ["2:153"])
                if mode == "page":
                    self.assertEqual(row["related"], ["2:46"])

    def test_bookmark_uses_server_editions(self):
        verse = dict(
            verse_key="42:5",
            arabic="original",
            english="en",
            translation_balagh="ur",
            translation_jawadi="jawadi",
        )

        def reply(name, **args):
            if name == "fetch_translation":
                self.assertNotIn("edition", args)
                self.assertEqual((args["surah"], args["ayah"]), (42, 5))
                return {"verses": [verse], "sources": {"arabic": {"source": "sample"}}}
            return self.response(name, **args)

        with patch.object(study, "Client") as client:
            client.return_value.tool.side_effect = reply
            row = study.study("play 42:5", generate=False)["results"][0]
            self.assertEqual(row["provider"], "https://quran.idiaz.io/mcp")
            self.assertEqual(row["arabicSource"]["source"], "sample")
            self.assertEqual(
                [v["text"] for v in row["editions"]], ["en", "ur", "jawadi"]
            )

    def test_wrong_reference(self):
        with patch.object(study, "Client") as client:
            client.return_value.tool.side_effect = self.response
            self.assertEqual(study.study("1:1")["results"], [])

    def test_english_namoona(self):
        for payload in [
            dict(content="urdu\n\n---\n\ncommentary"),
            dict(content_ur="urdu", content_en="commentary"),
        ]:
            with patch.object(
                study,
                "optional",
                return_value={"verse_key": "2:45", "tafseer_e_namoona": payload},
            ):
                row = study.enrich(
                    dict(self.row, english="primary\n[Shakir]: alternate")
                )
                study.detail(None, row, {}, "tafsir", 0)
                self.assertEqual(row["editions"][0]["id"], "namoona-en")
                self.assertEqual(row["editions"][0]["text"], "primary")
                self.assertEqual(row["sections"][0]["text"], "commentary")
                self.assertEqual(row["sections"][1]["text"], "urdu")

    def test_invalid(self):
        with self.assertRaises(ValueError):
            study.enrich({"verse_key": "2:45/other"})

    def test_summary(self):
        with patch.dict(
            study.os.environ, {"QURAN_OLLAMA_MODEL": "local"}
        ), patch.object(study.http, "urlopen") as post:
            result = post.return_value.__enter__.return_value
            result.read.return_value = b'{"response":"Answer [2:45]"}'
            rows = [dict(ayah_key="2:45", translation="Sample")]
            self.assertEqual(study.summary("question", rows), "Answer [2:45]")
            result.read.return_value = b'{"response":"Answer [3:7]"}'
            self.assertEqual(study.summary("question", rows), "")


if __name__ == "__main__":
    unittest.main()
