from django.db import models

class Category(models.Model):
    name = models.CharField(verbose_name="Kategoriya nomi", max_length=100)
    slug = models.SlugField(verbose_name="Slug", max_length=120, unique=True, blank=True)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def __str__(self):
        return self.name

class Brand(models.Model):
    name = models.CharField(verbose_name="Brend nomi", max_length=100, unique=True)
    slug = models.SlugField(verbose_name="Slug", max_length=120, unique=True, blank=True)

    class Meta:
        verbose_name = "Brend"
        verbose_name_plural = "Brendlar"
        ordering = ['name']

    def __str__(self):
        return self.name

class CarModel(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="models", verbose_name="Brend")
    name = models.CharField(verbose_name="Model nomi", max_length=100)
    slug = models.SlugField(verbose_name="Slug", max_length=120, unique=True, blank=True)

    class Meta:
        verbose_name = "Model"
        verbose_name_plural = "Modellar"
        unique_together = ('brand', 'name')
        ordering = ['brand', 'name']

    def __str__(self):
        return f"{self.brand.name} {self.name}"

class Vehicle(models.Model):
    TRANSMISSION_CHOICES = (
        ('mexanika', 'Mexanika'),
        ('avtomat', 'Avtomat'),
        ('variator', 'Variator'),
        ('robot', 'Robot'),
    )

    FUEL_CHOICES = (
        ('benzin', 'Benzin'),
        ('metan', 'Gaz (Metan)'),
        ('propan', 'Gaz (Propan)'),
        ('elektr', 'Elektr'),
        ('gibrid', 'Gibrid'),
    )

    LOCATION_CHOICES = (
        ('tashkent_city', 'Toshkent sh.'),
        ('tashkent_region', 'Toshkent vil.'),
        ('samarkand', 'Samarqand'),
        ('andijan', 'Andijon'),
        ('fergana', 'Farg\'ona'),
        ('namangan', 'Namangan'),
        ('bukhara', 'Buxoro'),
        ('navoiy', 'Navoiy'),
        ('kashkadarya', 'Qashqadaryo'),
        ('surxondarya', 'Surxondaryo'),
        ('jizzakh', 'Jizzax'),
        ('sirdaryo', 'Sirdaryo'),
        ('khorazm', 'Xorazm'),
        ('karakalpakstan', 'Qoraqalpog\'iston R.'),
    )

    CURRENCY_CHOICES = (
        ('USD', '$ (USD)'),
        ('UZS', 'so\'m (UZS)'),
    )

    title = models.CharField(verbose_name="Sarlavha", max_length=200, blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="vehicles", verbose_name="Kategoriya")
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name="vehicles", verbose_name="Brend")
    model = models.ForeignKey(CarModel, on_delete=models.PROTECT, related_name="vehicles", verbose_name="Model")
    year = models.PositiveIntegerField(verbose_name="Ishlab chiqarilgan yili")
    price = models.DecimalField(verbose_name="Narxi", max_digits=12, decimal_places=2)
    currency = models.CharField(verbose_name="Valyuta", max_length=10, choices=CURRENCY_CHOICES, default='USD')
    mileage = models.PositiveIntegerField(verbose_name="Yurgan masofasi (km)")
    transmission = models.CharField(verbose_name="Uzatish qutisi", max_length=20, choices=TRANSMISSION_CHOICES, default='avtomat')
    fuel_type = models.CharField(verbose_name="Yoqilg'i turi", max_length=20, choices=FUEL_CHOICES, default='benzin')
    engine_volume = models.DecimalField(verbose_name="Dvigatel hajmi (L)", max_digits=3, decimal_places=1, default=1.5)
    color = models.CharField(verbose_name="Rangi", max_length=50, default="Oq")
    description = models.TextField(verbose_name="Qo'shimcha ma'lumot", blank=True)
    location = models.CharField(verbose_name="Hudud", max_length=30, choices=LOCATION_CHOICES, default='tashkent_city')
    
    # Seller info
    owner_name = models.CharField(verbose_name="Loyiha egasi / Sotuvchi", max_length=100, default="Azimov Izzatillo")
    phone_number = models.CharField(verbose_name="Telefon raqami", max_length=30, default="+998 91 790 29 27")
    
    is_active = models.BooleanField(verbose_name="Faol", default=True)
    is_featured = models.BooleanField(verbose_name="Tavsiya etilgan", default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Transport vositasi"
        verbose_name_plural = "Transport vositalari"
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.title:
            self.title = f"{self.brand.name} {self.model.name}, {self.year}-yil"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} - {self.price} {self.currency}"

class VehicleImage(models.Model):
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name="images", verbose_name="Mashina")
    image = models.ImageField(verbose_name="Rasm", upload_to="vehicles/")
    is_main = models.BooleanField(verbose_name="Asosiy rasm", default=False)

    class Meta:
        verbose_name = "Mashina rasmi"
        verbose_name_plural = "Mashina rasmlari"

class Inquiry(models.Model):
    vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL, null=True, blank=True, related_name="inquiries", verbose_name="Mashina")
    name = models.CharField(verbose_name="Ismingiz", max_length=100)
    phone_number = models.CharField(verbose_name="Telefon raqamingiz", max_length=30)
    message = models.TextField(verbose_name="Xabar matni", blank=True)
    is_resolved = models.BooleanField(verbose_name="Ko'rib chiqildi", default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Murojaat"
        verbose_name_plural = "Murojaatlar"
        ordering = ['-created_at']

    def __str__(self):
        return f"Murojaat: {self.name} ({self.phone_number})"