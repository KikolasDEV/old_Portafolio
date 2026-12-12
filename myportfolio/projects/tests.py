import re
from pathlib import Path

from django.contrib.staticfiles import finders
from django.test import SimpleTestCase, override_settings


@override_settings(SESSION_ENGINE="django.contrib.sessions.backends.signed_cookies")
class PortfolioContentTests(SimpleTestCase):
    def section(self, response, section_id):
        html = response.content.decode()
        return html.split(f'id="{section_id}"', 1)[1].split("</section>", 1)[0]

    def test_spanish_cv_download(self):
        response = self.client.get("/", {"lang": "es"})

        self.assertContains(response, '<html lang="es">')
        self.assertContains(response, 'href="/static/CV_Maestro.pdf"')
        self.assertContains(response, 'download="CV_Maestro.pdf"')
        self.assertContains(response, "Descargar CV")
        self.assertNotContains(response, "CV_Maestro_EN.pdf")
        self.assertNotContains(response, "CV_Jose_Francisco_Gonzalez_Amarillo")

    def test_english_cv_download(self):
        response = self.client.get("/", {"lang": "en"})

        self.assertContains(response, '<html lang="en">')
        self.assertContains(response, 'href="/static/CV_Maestro_EN.pdf"')
        self.assertContains(response, 'download="CV_Maestro_EN.pdf"')
        self.assertContains(response, "Download CV")
        self.assertNotContains(response, 'href="/static/CV_Maestro.pdf"')
        self.assertNotContains(response, "CV_Jose_Francisco_Gonzalez_Amarillo")

    def test_language_selection_persists_and_can_switch_back(self):
        self.client.get("/", {"lang": "en"})
        self.assertContains(self.client.get("/"), 'download="CV_Maestro_EN.pdf"')

        self.client.get("/", {"lang": "es"})
        self.assertContains(self.client.get("/"), 'download="CV_Maestro.pdf"')

    def test_about_me_is_bilingual_without_repeating_the_project(self):
        for lang, heading, experience, availability in [
            ("es", "Sobre mí", "más de un año", "incorporación inmediata"),
            ("en", "About Me", "over a year", "available to start immediately"),
        ]:
            with self.subTest(lang=lang):
                response = self.client.get("/", {"lang": lang})
                self.assertEqual(response.status_code, 200)
                about = self.section(response, "sobre-mi")

                for text in [
                    heading, experience, availability, "Kiko", "DYPAI", "DAM", "DAW",
                    "BIG School", "Next.js", "GitHub Copilot",
                    "Spec-Driven Development (SDD)",
                ]:
                    self.assertIn(text, about)
                self.assertNotIn("Yellow Airline", about)
                self.assertContains(response, "Full Stack Developer")
                self.assertNotContains(response, "Developer Jr.")

    def test_main_stack_prioritizes_frontend_ai_python_and_java(self):
        response = self.client.get("/")
        presentation = self.section(response, "presentacion")
        stack = presentation.split('class="technologies', 1)[1]
        technologies = re.findall(r'<img\b[^>]*\balt="([^"]+)"', stack)

        self.assertEqual(technologies, [
            "JavaScript", "TypeScript", "React", "Angular", "Next.js",
            "Claude Code", "OpenCode", "GitHub Copilot", "GPT / OpenAI", "Gemini", "v0",
            "Python", "Django", "Flask", "FastAPI", "Java", "Spring Boot",
            "HTML", "CSS", "Tailwind CSS", "MySQL", "PostgreSQL", "MongoDB",
            "Git", "GitHub", "AWS", "Docker",
        ])
        # SQLite remains accurate in the older projects, but not in the main stack.
        self.assertNotIn("SQLite", stack)
        self.assertContains(response, "SQLite")

    def test_yellow_airline_uses_current_architecture_and_localized_content(self):
        for lang, payment_text, tests_text, code_label in [
            ("es", "pagos de prueba con Stripe", "69 pruebas automatizadas", "Ver código"),
            ("en", "Stripe test payments", "69 automated tests", "Source Code"),
        ]:
            with self.subTest(lang=lang):
                response = self.client.get("/", {"lang": lang})
                self.assertEqual(response.status_code, 200)
                project = self.section(response, "proyectos").split(
                    'id="java-projects"', 1
                )[0]

                for text in [
                    'href="https://yellow-airline-next.vercel.app/"',
                    'href="https://github.com/KikolasDEV/yellow-airline"',
                    'src="/static/images/proyectos/yellow-airline.webp"',
                    'alt="Next.js"', "Prisma", "PostgreSQL", "Vercel",
                    "Vitest", "Playwright", "GitHub Actions", payment_text,
                    tests_text, code_label,
                ]:
                    self.assertIn(text, project)
                self.assertNotIn("https://yellow-airline.vercel.app/", project)
                self.assertNotIn("Railway", project)

    def test_updated_static_assets_exist(self):
        for asset in [
            "CV_Maestro.pdf",
            "CV_Maestro_EN.pdf",
            "images/tecnologias/nextjs.svg",
            "images/tecnologias/copilot_dark.svg",
            "images/proyectos/yellow-airline.webp",
        ]:
            with self.subTest(asset=asset):
                path = finders.find(asset)
                self.assertIsNotNone(path)
                self.assertGreater(Path(path).stat().st_size, 0)
                if asset.endswith(".pdf"):
                    with Path(path).open("rb") as pdf:
                        self.assertEqual(pdf.read(5), b"%PDF-")
