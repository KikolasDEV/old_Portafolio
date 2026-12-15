import os
from smtplib import SMTPException
from xml.etree import ElementTree

from django.contrib import messages
from django.core.mail import send_mail
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.templatetags.static import static
from django.urls import reverse
from django.utils.translation import override
from django.views.decorators.http import require_safe, require_http_methods

from .forms import ContactForm


LANGUAGES = ("es", "en")


def remember_language(request, lang):
    if request.session.get("portfolio_language") != lang:
        request.session["portfolio_language"] = lang


def preferred_language(request):
    lang = request.GET.get("lang")
    if lang in LANGUAGES:
        remember_language(request, lang)
        return lang
    saved = request.session.get("portfolio_language")
    return saved if saved in LANGUAGES else "es"


def page_context(request, lang, page):
    remember_language(request, lang)
    paths = {code: reverse(f"{page}_{code}") for code in LANGUAGES}
    image = "images/proyectos/yellow-airline.webp" if page == "case" else "images/kiko-portrait.webp"
    return {
        "lang": lang,
        "home_url": reverse(f"home_{lang}"),
        "case_url": reverse(f"case_{lang}"),
        "es_url": paths["es"],
        "en_url": paths["en"],
        "absolute_es_url": request.build_absolute_uri(paths["es"]),
        "absolute_en_url": request.build_absolute_uri(paths["en"]),
        "canonical_url": request.build_absolute_uri(paths[lang]),
        "og_image_url": request.build_absolute_uri(static(image)),
    }


@require_http_methods(["GET", "HEAD", "POST"])
def entry(request):
    lang = preferred_language(request)
    if request.method == "POST":
        return index(request, lang)
    return redirect(f"home_{lang}")


def deliver_contact(form):
    recipient = os.getenv("MAIL_RECIPIENT")
    if not recipient:
        return False
    data = form.cleaned_data
    return send_mail(
        f"Nuevo mensaje de tu portafolio -> {data['asunto']}",
        f"Nombre: {data['nombre']}\nCorreo: {data['email']}\nAsunto: {data['asunto']}\nMensaje: {data['mensaje']}",
        os.getenv("MAIL_USERNAME"),
        [recipient],
    )


@require_http_methods(["GET", "HEAD", "POST"])
def index(request, lang):
    context = page_context(request, lang, "home")
    with override(lang):
        form = ContactForm(request.POST if request.method == "POST" else None, lang=lang)
        if form.is_bound and form.is_valid():
            try:
                sent = deliver_contact(form)
            except (SMTPException, OSError):
                sent = False
            if sent:
                messages.success(request, "Message sent. Thanks for reaching out!" if lang == "en"
                                 else "Mensaje enviado. ¡Gracias por contactarme!")
                return redirect(context["home_url"] + "#contacto")
            form.add_error(None, "Your message couldn't be sent. Please try again or email me directly."
                           if lang == "en" else
                           "No se ha podido enviar el mensaje. Inténtalo de nuevo o escríbeme por correo.")
        return render(request, "projects/index.html", {**context, "form": form})


@require_safe
def case(request, lang):
    with override(lang):
        return render(request, "projects/yellow_airline.html", page_context(request, lang, "case"))


@require_safe
def legacy_projects(request):
    return redirect(reverse(f"home_{preferred_language(request)}") + "#proyectos")


@require_safe
def sitemap(request):
    root = ElementTree.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for page in ("home", "case"):
        for lang in LANGUAGES:
            url = ElementTree.SubElement(root, "url")
            ElementTree.SubElement(url, "loc").text = request.build_absolute_uri(reverse(f"{page}_{lang}"))
    return HttpResponse(ElementTree.tostring(root, encoding="utf-8", xml_declaration=True),
                        content_type="application/xml")


@require_safe
def robots(request):
    sitemap_url = request.build_absolute_uri(reverse("sitemap"))
    return HttpResponse(f"User-agent: *\nDisallow: /admin/\nSitemap: {sitemap_url}\n", content_type="text/plain")
