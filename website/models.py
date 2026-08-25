from django.db import models

from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class TeamMember(models.Model):
    ROLE_CHOICES = [
        ("leader", "Leader"),
        ("dancer", "Dancer"),
        ("choreographer", "Choreographer"),
        ("manager", "Manager"),
        ("other", "Other"),
    ]

    name = models.CharField(max_length=150)
    role = models.CharField(
        max_length=30,
        choices=ROLE_CHOICES,
        default="dancer",
    )
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    bio = models.TextField(blank=True)
    photo = models.ImageField(
        upload_to="team/",
        blank=True,
        null=True,
    )
    joining_date = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Program(models.Model):
    STATUS_CHOICES = [
        ("planned", "Planned"),
        ("confirmed", "Confirmed"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    event_date = models.DateField()
    venue = models.CharField(max_length=250, blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="planned",
    )
    agreed_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00"),
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-event_date"]

    def __str__(self):
        return self.title


class Payment(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ("cash", "Cash"),
        ("upi", "UPI"),
        ("bank", "Bank Transfer"),
        ("other", "Other"),
    ]

    program = models.ForeignKey(
        Program,
        on_delete=models.CASCADE,
        related_name="payments",
    )
    payer = models.CharField(max_length=150)
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    payment_date = models.DateField()
    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        default="upi",
    )
    reference = models.CharField(max_length=150, blank=True)
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-payment_date"]

    def __str__(self):
        return f"{self.payer} - ₹{self.amount}"


class Salary(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("paid", "Paid"),
    ]

    member = models.ForeignKey(
        TeamMember,
        on_delete=models.CASCADE,
        related_name="salaries",
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    payment_month = models.DateField(
        help_text="Use the first day of the salary month.",
    )
    payment_date = models.DateField(blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending",
    )
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-payment_month"]

    def __str__(self):
        return f"{self.member.name} - ₹{self.amount}"


class Expense(models.Model):
    CATEGORY_CHOICES = [
        ("travel", "Travel"),
        ("costume", "Costume"),
        ("music", "Music"),
        ("equipment", "Equipment"),
        ("food", "Food"),
        ("venue", "Venue"),
        ("marketing", "Marketing"),
        ("other", "Other"),
    ]

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="other",
    )
    description = models.CharField(max_length=250)
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    expense_date = models.DateField()
    paid_by = models.ForeignKey(
        TeamMember,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="expenses",
    )
    receipt = models.ImageField(
        upload_to="receipts/",
        blank=True,
        null=True,
    )
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-expense_date"]

    def __str__(self):
        return f"{self.description} - ₹{self.amount}"


class Song(models.Model):
    title = models.CharField(max_length=200)
    artist = models.CharField(max_length=150, blank=True)
    language = models.CharField(max_length=50, blank=True)
    duration = models.CharField(
        max_length=20,
        blank=True,
        help_text="Example: 4:32",
    )
    link = models.URLField(blank=True)
    notes = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class GalleryItem(models.Model):
    MEDIA_TYPE_CHOICES = [
        ("image", "Image"),
        ("video", "Video"),
    ]

    title = models.CharField(max_length=200)
    media_type = models.CharField(
        max_length=20,
        choices=MEDIA_TYPE_CHOICES,
        default="image",
    )
    image = models.ImageField(
        upload_to="gallery/",
        blank=True,
        null=True,
    )
    video_url = models.URLField(blank=True)
    description = models.TextField(blank=True)
    event_date = models.DateField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-event_date", "-created_at"]

    def __str__(self):
        return self.title