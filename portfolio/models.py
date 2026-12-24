
from django.db import models
from django.utils.text import slugify


class Project(models.Model):

    CATEGORY_CHOICES = [
        ("web-development", "Web Development"),
        ("cloud-devops", "Cloud & DevOps"),
        ("photography", "Photography & Editing"),
        ("digital-marketing", "Digital Marketing"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="other"
    )

    short_description = models.TextField()
    technologies = models.CharField(
        max_length=300,
        help_text="Separate technologies with commas."
    )

    thumbnail = models.ImageField(
        upload_to="projects/",
        blank=True,
        null=True
    )

    github_url = models.URLField(blank=True)
    live_url = models.URLField(
        blank=True,
        help_text="Leave empty if the project is not live."
    )

    is_featured = models.BooleanField(
        default=False,
        verbose_name="Display on homepage"
    )

    is_published = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Project"
        verbose_name_plural = "Projects"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)
        
    @property
    def technology_list(self):
        return [
            technology.strip()
            for technology in self.technologies.split(",")
            if technology.strip()
        ]

    def __str__(self):
        return self.title



class CreativeWork(models.Model):

    CATEGORY_CHOICES = [
        # Photography & Editing
        ("portrait", "Portrait Photography"),
        ("events", "Event Photography"),
        ("product", "Product Photography"),
        ("creative", "Creative Photography"),
        ("editing", "Photo Editing"),

        # Digital Marketing
        ("digital-marketing", "Digital Marketing"),

        # Other
        ("other", "Other"),
    ]

    title = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True,
        blank=True
    )

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="other"
    )

    description = models.TextField(blank=True)
    
    project_story = models.TextField(
        blank=True,
        help_text="Tell the story behind this photography project."
    )

    shoot_location = models.CharField(
        max_length=200,
        blank=True,
        help_text="Example: Marina Beach, Chennai."
    )

    editing_details = models.TextField(
        blank=True,
        help_text="Describe the editing, retouching or colour grading."
    )
    model_instagram = models.URLField(
        blank=True,
        help_text="Model's Instagram profile URL (with permission)."
    )

    photographer_instagram = models.URLField(
        blank=True,
        help_text="Your photography Instagram profile URL."
    )

    cover_image = models.ImageField(
        upload_to="creative/cover/"
    )
    
    COVER_POSITION_CHOICES = [
        ("center center", "Center"),
        ("center top", "Top"),
        ("center 25%", "Upper"),
        ("center 35%", "Upper Middle"),
        ("center 50%", "Middle"),
        ("center 65%", "Lower Middle"),
        ("center bottom", "Bottom"),
    ]

    cover_position = models.CharField(
        max_length=30,
        choices=COVER_POSITION_CHOICES,
        default="center center",
        help_text="Adjust how the cover image is positioned."
    )

    is_featured = models.BooleanField(
        default=False,
        verbose_name="Display on homepage"
    )

    is_published = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title



class CreativeImage(models.Model):

    creative_work = models.ForeignKey(
        CreativeWork,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.ImageField(
        upload_to="creative/gallery/"
    )

    caption = models.CharField(
        max_length=200,
        blank=True
    )

    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.creative_work.title} - Image {self.id}"



class ContactEnquiry(models.Model):

    SERVICE_CHOICES = [
        ("devops", "Cloud & DevOps"),
        ("web-development", "Web Development"),
        ("python", "Python / Django Development"),
        ("photography", "Photography & Editing"),
        ("other", "Other"),
    ]

    BUDGET_CHOICES = [
        ("below-5k", "Below ₹5,000"),
        ("5k-10k", "₹5,000 – ₹10,000"),
        ("10k-25k", "₹10,000 – ₹25,000"),
        ("25k-50k", "₹25,000 – ₹50,000"),
        ("above-50k", "Above ₹50,000"),
        ("discuss", "Let's Discuss"),
    ]

    STATUS_CHOICES = [
        ("new", "New"),
        ("contacted", "Contacted"),
        ("in-progress", "In Progress"),
        ("completed", "Completed"),
        ("closed", "Closed"),
    ]

    name = models.CharField(max_length=150)
    email = models.EmailField()
    company_name = models.CharField(max_length=200, blank=True)

    service = models.CharField(
        max_length=30,
        choices=SERVICE_CHOICES
    )

    budget = models.CharField(
        max_length=20,
        choices=BUDGET_CHOICES,
        default="discuss"
    )

    project_details = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Enquiry"
        verbose_name_plural = "Contact Enquiries"

    def __str__(self):
        return f"{self.name} - {self.get_service_display()}"
