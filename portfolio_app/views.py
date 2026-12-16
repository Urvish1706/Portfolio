from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import HttpResponse

from .forms import ContactForm
from .models import (
    Hero,
    About,
    Skill,
    Project,
    Experience,
    Education,
    Certificate,
    Resume,
)


def home(request):
    form = ContactForm()

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Thank you! Your message has been sent successfully."
            )
            return redirect("home")

    context = {
        "hero": Hero.objects.first(),
        "about": About.objects.first(),
        "skills": Skill.objects.all(),
        "projects": Project.objects.all(),
        "experiences": Experience.objects.all(),
        "educations": Education.objects.all(),
        "certificates": Certificate.objects.all(),
        "resume": Resume.objects.first(),
        "form": form,
    }

    return render(request, "index.html", context)


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)

    return render(
        request,
        "project_detail.html",
        {
            "project": project,
        }
    )

def robots_txt(request):
    return HttpResponse(
        "User-agent: *\n"
        "Allow: /\n"
        "Sitemap: https://urvishpatel.pythonanywhere.com/sitemap.xml",
        content_type="text/plain",
    )