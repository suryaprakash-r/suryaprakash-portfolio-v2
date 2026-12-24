from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Project, CreativeWork
from .forms import ContactEnquiryForm
from django.conf import settings
from django.core.mail import send_mail, EmailMessage, EmailMultiAlternatives
from django.template.loader import render_to_string
import logging

logger = logging.getLogger(__name__)


def home(request):
    featured_projects = Project.objects.filter(
        is_featured=True,
        is_published=True
    )[:5]

    featured_creative_works = CreativeWork.objects.filter(
        is_featured=True,
        is_published=True
    ).order_by("-created_at")[:5]

    context = {
        "featured_projects": featured_projects,
        "featured_creative_works": featured_creative_works,
    }

    return render(request, "portfolio/home.html", context)



def services(request):
    return render(request, "portfolio/services.html")



def project_list(request):
    selected_category = request.GET.get("category", "")

    projects = Project.objects.none()
    creative_works = CreativeWork.objects.none()

    if selected_category == "photography":
        creative_works = CreativeWork.objects.filter(
            is_published=True,
            category__in=[
                "portrait",
                "events",
                "product",
                "creative",
                "editing",
            ]
        )

    elif selected_category == "digital-marketing":
        creative_works = CreativeWork.objects.filter(
            is_published=True,
            category="digital-marketing"
        )

    elif selected_category:
        projects = Project.objects.filter(
            is_published=True,
            category=selected_category
        )

    else:
        projects = Project.objects.filter(
            is_published=True
        ).exclude(
            category__in=["photography", "digital-marketing"]
        )

        creative_works = CreativeWork.objects.filter(
            is_published=True,
            category__in=[
                "portrait",
                "events",
                "product",
                "creative",
                "editing",
                "digital-marketing",
            ]
        )

    context = {
        "projects": projects,
        "creative_works": creative_works,
        "categories": Project.CATEGORY_CHOICES,
        "selected_category": selected_category,
    }

    return render(
        request,
        "portfolio/projects.html",
        context
    )



def creative_work_detail(request, slug):
    creative_work = get_object_or_404(
        CreativeWork,
        slug=slug,
        is_published=True
    )

    related_works = CreativeWork.objects.filter(
        is_published=True,
        category=creative_work.category
    ).exclude(
        id=creative_work.id
    ).order_by("-created_at")[:3]

    context = {
        "creative_work": creative_work,
        "related_works": related_works,
    }

    return render(
        request,
        "portfolio/creative_work_detail.html",
        context
    )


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
            enquiry = form.save()

            messages.success(
                request,
                f"Thank you! Your enquiry has been submitted successfully. "
                f"Reference ID: #{enquiry.pk}. "
                "I'll review your requirements and get back to you soon."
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
