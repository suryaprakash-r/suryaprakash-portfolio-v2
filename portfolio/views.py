from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Project, CreativeWork
from .forms import ContactEnquiryForm


def home(request):
    featured_projects = Project.objects.filter(
        is_featured=True,
        is_published=True
    )[:5]

    context = {
        "featured_projects": featured_projects,
    }

    return render(request, "portfolio/home.html", context)



def services(request):
    return render(request, "portfolio/services.html")


def project_list(request):
    projects = Project.objects.filter(is_published=True)

    selected_category = request.GET.get("category", "")

    if selected_category:
        projects = projects.filter(category=selected_category)

    context = {
        "projects": projects,
        "categories": Project.CATEGORY_CHOICES,
        "selected_category": selected_category,
    }

    return render(request, "portfolio/projects.html", context)


def creative_works(request):
    creative_works = CreativeWork.objects.filter(
        is_published=True
    )

    selected_category = request.GET.get("category", "")

    valid_categories = [
        value for value, label in CreativeWork.CATEGORY_CHOICES
    ]

    if selected_category in valid_categories:
        creative_works = creative_works.filter(
            category=selected_category
        )

    context = {
        "creative_works": creative_works,
        "categories": CreativeWork.CATEGORY_CHOICES,
        "selected_category": selected_category,
    }

    return render(
        request,
        "portfolio/creative_works.html",
        context
    )
    


def contact(request):

    if request.method == "POST":
        form = ContactEnquiryForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Thank you! Your enquiry has been submitted successfully. I'll get back to you soon."
            )

            return redirect("contact")

    else:
        form = ContactEnquiryForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "portfolio/contact.html",
        context
    )
