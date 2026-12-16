from html.parser import HTMLParser
from pathlib import Path
from smtplib import SMTPException
from unittest.mock import patch
from xml.etree import ElementTree

from django.contrib.staticfiles import finders
from django.test import SimpleTestCase, override_settings


HOMES = {"es": "/es/", "en": "/en/"}
CASES = {"es": "/es/proyectos/yellow-airline/", "en": "/en/projects/yellow-airline/"}
CONTACT = {"nombre": "Test", "email": "test@example.com", "asunto": "Portfolio test",
           "mensaje": "A test message, not a real email."}


class Document(HTMLParser):
    def __init__(self, response):
        super().__init__()
        self.tags = []
        self.feed(response.content.decode())

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def matching(self, tag, **attrs):
        return [values for name, values in self.tags
                if name == tag and all(values.get(k) == v for k, v in attrs.items())]


@override_settings(SESSION_ENGINE="django.contrib.sessions.backends.signed_cookies")
class PortfolioTests(SimpleTestCase):
    def setUp(self):
        self.enterContext(patch.dict("os.environ", {"MAIL_RECIPIENT": "owner@example.com"}))

    def test_language_redirects_and_preference(self):
        for path, target in [("/", "/es/"), ("/?lang=en", "/en/"), ("/", "/en/"),
                             ("/?lang=fr", "/en/"), ("/?lang=es", "/es/"), ("/", "/es/")]:
            self.assertRedirects(self.client.get(path), target, fetch_redirect_response=False)
        self.client.get(CASES["en"])
        self.assertRedirects(self.client.get("/"), "/en/", fetch_redirect_response=False)

    def test_old_categories(self):
        for lang in HOMES:
            self.client.get("/", {"lang": lang})
            for path in ["/backend/", "/websites/", "/games/"]:
                self.assertRedirects(self.client.get(path), HOMES[lang] + "#proyectos",
                                     fetch_redirect_response=False)

    def test_canonical_pages_and_language_switch(self):
        for pages in [HOMES, CASES]:
            for lang, path in pages.items():
                with self.subTest(path=path):
                    response = self.client.get(path, {"source": "test"}, secure=True)
                    self.assertEqual(response.status_code, 200)
                    doc = Document(response)
                    self.assertTrue(doc.matching("html", lang=lang))
                    self.assertEqual(len(doc.matching("h1")), 1)
                    self.assertTrue(doc.matching("link", rel="canonical", href="https://testserver" + path))
                    for code, alternate in pages.items():
                        self.assertTrue(doc.matching("link", rel="alternate", hreflang=code,
                                                     href="https://testserver" + alternate))
                    self.assertTrue(doc.matching("a", href=pages["en" if lang == "es" else "es"]))
                    image = doc.matching("meta", property="og:image")[0]["content"]
                    self.assertTrue(image.startswith("https://testserver/static/"))
                    self.assertIsNotNone(finders.find(image.split("/static/")[1]))

    def test_home_navigation_and_download(self):
        for lang, path in HOMES.items():
            response = self.client.get(path)
            doc = Document(response)
            ids = {values["id"] for _, values in doc.tags if "id" in values}
            self.assertTrue({"proyectos", "experiencia", "archivo", "contacto", "sobre-mi", "formacion",
                             "conocimientos-timeline", "main-content", "presentacion"} <= ids)
            self.assertTrue(doc.matching("a", href=path + "#formacion"))
            self.assertTrue(doc.matching("a", href=path + "#conocimientos-timeline"))
            section_positions = {
                attrs["id"]: index for index, (tag, attrs) in enumerate(doc.tags)
                if tag == "section" and attrs.get("id")
            }
            self.assertEqual(
                sorted(section_positions, key=section_positions.get),
                ["presentacion", "proyectos", "experiencia", "archivo", "conocimientos-timeline",
                 "sobre-mi", "contacto"],
            )
            self.assertTrue(doc.matching("a", href=CASES[lang]))
            content = response.content.decode()
            skills_label = "Skills" if lang == "en" else "Competencias"
            self.assertIn(f">{skills_label}</a>", content)
            self.assertIn("Python and Django FullStack Developer Bootcamp · Udemy, 2024", content)
            self.assertIn("The Complete Python Pro Bootcamp · Udemy, 2024", content)
            cv = "CV_Maestro_EN.pdf" if lang == "en" else "CV_Maestro.pdf"
            self.assertTrue(doc.matching("a", href="/static/" + cv))
            with Path(finders.find(cv)).open("rb") as pdf:
                self.assertEqual(pdf.read(5), b"%PDF-")
            for anchor in doc.matching("a"):
                href = anchor.get("href", "")
                if href.startswith(("#", path + "#")):
                    self.assertIn(href.split("#", 1)[1], ids)

    def test_case_links_to_demo_and_source(self):
        for path in CASES.values():
            doc = Document(self.client.get(path))
            self.assertTrue(doc.matching("a", href="https://yellow-airline-next.vercel.app/"))
            self.assertTrue(any(link.get("href", "").startswith("https://github.com/KikolasDEV/yellow-airline/tree/")
                                for link in doc.matching("a")))

    def test_search_engine_endpoints(self):
        response = self.client.get("/sitemap.xml", secure=True)
        self.assertEqual(response.status_code, 200)
        root = ElementTree.fromstring(response.content)
        locations = root.findall("{*}url/{*}loc")
        self.assertCountEqual([loc.text for loc in locations],
                              ["https://testserver" + path for path in [*HOMES.values(), *CASES.values()]])
        self.assertContains(self.client.get("/robots.txt", secure=True), "Sitemap: https://testserver/sitemap.xml")

    @patch("projects.views.send_mail", return_value=1)
    def test_contact_success_and_legacy_post(self, send):
        for path, lang in [("/es/", "es"), ("/en/", "en"), ("/?lang=en", "en")]:
            send.reset_mock()
            response = self.client.post(path, CONTACT, follow=True)
            self.assertEqual(response.redirect_chain, [(HOMES[lang] + "#contacto", 302)])
            self.assertContains(response, "Message sent." if lang == "en" else "Mensaje enviado.")
            send.assert_called_once()
            self.assertIn(CONTACT["email"], send.call_args.args[1])
            self.client.get(HOMES[lang])
            send.assert_called_once()

    @patch("projects.views.send_mail")
    def test_contact_validation_is_localized_and_accessible(self, send):
        for lang, error in [("en", "This field is required."), ("es", "Este campo es obligatorio.")]:
            response = self.client.post(HOMES[lang], {**CONTACT, "email": "invalid", "mensaje": ""})
            self.assertContains(response, error)
            doc = Document(response)
            self.assertTrue(doc.matching("input", name="asunto", value=CONTACT["asunto"]))
            self.assertTrue(doc.matching("label", **{"for": "id_email"}))
            email = doc.matching("input", name="email")[0]
            self.assertEqual(email["aria-invalid"], "true")
            ids = {attrs.get("id") for _, attrs in doc.tags}
            for target in email["aria-describedby"].split():
                self.assertIn(target, ids)
            self.assertContains(response, 'role="alert"')
        send.assert_not_called()

    @patch("projects.views.send_mail")
    def test_subject_rejects_embedded_newlines(self, send):
        response = self.client.post("/en/", {**CONTACT, "asunto": "First\nSecond"})
        self.assertTrue(response.context["form"].has_error("asunto"))
        send.assert_not_called()

    @patch("projects.views.send_mail")
    def test_delivery_failure_keeps_message_and_offers_email(self, send):
        for lang, error in [("en", "email me directly"), ("es", "escríbeme por correo")]:
            for outcome in [SMTPException("Test failure"), OSError("Unavailable"), 0]:
                send.side_effect = [outcome]
                response = self.client.post(HOMES[lang], CONTACT)
                self.assertContains(response, error)
                self.assertContains(response, CONTACT["mensaje"])
                self.assertContains(response, 'href="mailto:kikoamarillo94@gmail.com"')
