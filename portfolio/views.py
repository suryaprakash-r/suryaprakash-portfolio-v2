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

            client_email = form.cleaned_data["email"]
            client_name = form.cleaned_data["name"]

            # =====================================
            # EMAIL TEMPLATE CONTEXT
            # =====================================

            email_context = {
                "client_name": client_name,
                "client_email": client_email,
                "company_name": (
                    form.cleaned_data.get("company_name")
                    or "Not provided"
                ),
                "service": (
                    form.cleaned_data.get("service")
                    or "Not specified"
                ),
                "budget": (
                    form.cleaned_data.get("budget")
                    or "Not specified"
                ),
                "project_details": (
                    form.cleaned_data.get("project_details")
                    or "No details provided"
                ),
                "enquiry_id": enquiry.pk,
            }

            email_errors = []

            # =====================================
            # 1. CLIENT CONFIRMATION EMAIL
            # =====================================

            try:
                client_html = render_to_string(
                    "portfolio/emails/client_confirmation.html",
                    email_context
                )

                client_text = f"""
Hi {client_name},

Thank you for contacting Suryaprakash!

Your enquiry has been successfully received.

Enquiry Reference: #{enquiry.pk}

I'll review your requirements and get back to you soon.

Best regards,
Suryaprakash R
Freelancer
"""

                client_message = EmailMultiAlternatives(
                    subject="Thank you for contacting Suryaprakash!",
                    body=client_text,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[client_email],
                )

                client_message.attach_alternative(
                    client_html,
                    "text/html"
                )

                client_message.send(fail_silently=False)

            except Exception:
                logger.exception(
                    "Client confirmation email failed."
                )
                email_errors.append("client")

            # =====================================
            # 2. OWNER NOTIFICATION EMAIL
            # =====================================

            try:
                owner_html = render_to_string(
                    "portfolio/emails/owner_notification.html",
                    email_context
                )

                owner_text = f"""
New Portfolio Enquiry

CLIENT DETAILS
--------------

Name: {client_name}
Email: {client_email}
Company: {email_context["company_name"]}
Service: {email_context["service"]}
Budget: {email_context["budget"]}

PROJECT DETAILS
---------------

{email_context["project_details"]}

Enquiry ID: #{enquiry.pk}
"""

                owner_message = EmailMultiAlternatives(
                    subject=f"New Portfolio Enquiry - {client_name}",
                    body=owner_text,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[settings.EMAIL_HOST_USER],
                    reply_to=[client_email],
                )

                owner_message.attach_alternative(
                    owner_html,
                    "text/html"
                )

                owner_message.send(fail_silently=False)

            except Exception:
                logger.exception(
                    "Owner notification email failed."
                )
                email_errors.append("owner")

            # =====================================
            # 3. SUCCESS / FAILURE MESSAGE
            # =====================================

            if email_errors:
                messages.warning(
                    request,
                    "Your enquiry was submitted successfully, "
                    "but an email notification could not be sent."
                )

            else:
                messages.success(
                    request,
                    "Thank you! Your enquiry has been submitted "
                    "successfully. A confirmation email has been sent."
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
