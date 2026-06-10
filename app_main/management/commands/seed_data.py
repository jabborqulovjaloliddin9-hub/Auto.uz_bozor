import os
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from app_main.models import Category, Brand, CarModel, Vehicle, VehicleImage

class Command(BaseCommand):
    help = "Seeds the database with exactly 10 GM (Chevrolet) vehicles with model-accurate images."

    def handle(self, *args, **options):
        self.stdout.write("Eski ma'lumotlar tozalanmoqda...")
        # 1. Clear database to ensure only GM vehicles exist
        Vehicle.objects.all().delete()
        CarModel.objects.all().delete()
        Brand.objects.all().delete()
        Category.objects.all().delete()

        self.stdout.write("Baza GM avtomobillari bilan to'ldirilmoqda...")
        
        # 2. Create Categories
        categories_data = [
            ("Yengil avtomobillar", "yengil-avtomobillar"),
            ("Yo'ltanlamaslar", "yoltanlamaslar"),
            ("Yuk avtomobillari", "yuk-avtomobillari"),
        ]
        categories = {}
        for name, slug in categories_data:
            cat = Category.objects.create(name=name, slug=slug)
            categories[name] = cat
            self.stdout.write(f"Kategoriya: {name}")

        # 3. Create GM Brand (Chevrolet)
        brand = Brand.objects.create(name="Chevrolet", slug="chevrolet")
        self.stdout.write("Brend: Chevrolet")

        # 4. Create Models
        models_data = ["Cobalt", "Gentra", "Spark", "Nexia 3", "Damas", "Labo", "Tracker", "Malibu", "Captiva", "Onyx"]
        car_models = {}
        for m_name in models_data:
            m_slug = slugify(f"chevrolet-{m_name}")
            model = CarModel.objects.create(brand=brand, name=m_name, slug=m_slug)
            car_models[m_name] = model
            self.stdout.write(f"Model: {m_name}")

        # 5. Define 10 GM vehicles
        vehicles_list = [
            # 1. Cobalt
            {
                "model": "Cobalt", "category": "Yengil avtomobillar", "year": 2023, 
                "price": 13200, "currency": "USD", "mileage": 20000, "transmission": "avtomat", 
                "fuel_type": "benzin", "engine_volume": 1.5, "color": "To'q kulrang", "location": "andijan",
                "description": "Kobalt 4-pozitsiya, rangi to'q kulrang (GKM). Kraska toza, faqat uy-ish haydalgan. Yumshoq balonlar qo'yilgan. Xarajati yo'q, minishga tayyor.",
                "image_filename": "cobalt.png", "is_featured": True
            },
            # 2. Gentra
            {
                "model": "Gentra", "category": "Yengil avtomobillar", "year": 2022, 
                "price": 12500, "currency": "USD", "mileage": 45000, "transmission": "mexanika", 
                "fuel_type": "metan", "engine_volume": 1.5, "color": "Oq", "location": "tashkent_city",
                "description": "Chevrolet Gentra ideal holatda. Hech qanday ishi yo'q. Kraskasi toza. 4-pokoleniya metan gaz o'rnatilgan. Balonlari yangi, chexol-polik qilingan.",
                "image_filename": "gentra.png", "is_featured": True
            },
            # 3. Spark
            {
                "model": "Spark", "category": "Yengil avtomobillar", "year": 2021, 
                "price": 9500, "currency": "USD", "mileage": 55000, "transmission": "avtomat", 
                "fuel_type": "benzin", "engine_volume": 1.25, "color": "Kumushrang", "location": "samarkand",
                "description": "Chevrolet Spark 4-pozitsiya avtomat. Shaxsiy mashinamiz, toza va ehtiyotkorona minilgan. Kamchiliklari yo'q, moyi va filtrlari yangi o'zgargan.",
                "image_filename": "spark.png", "is_featured": False
            },
            # 4. Nexia 3
            {
                "model": "Nexia 3", "category": "Yengil avtomobillar", "year": 2022, 
                "price": 10800, "currency": "USD", "mileage": 35000, "transmission": "avtomat", 
                "fuel_type": "benzin", "engine_volume": 1.5, "color": "Oq", "location": "fergana",
                "description": "Nexia 3 LTZ avtomat. Kraskasi toza, 100% javob. Balonlar yangi taqilgan. Salon qismi juda toza saqlangan. Narxida ozgina kelishiladigan joyi bor.",
                "image_filename": "nexia3.png", "is_featured": False
            },
            # 5. Damas
            {
                "model": "Damas", "category": "Yuk avtomobillari", "year": 2023, 
                "price": 8500, "currency": "USD", "mileage": 15000, "transmission": "mexanika", 
                "fuel_type": "metan", "engine_volume": 0.8, "color": "Oq", "location": "bukhara",
                "description": "Damas Deluxe. Yangi holatda, yili 2023. Gaz baloni o'rnatilgan, chexol-polik va tanirovka qilingan. Ishga to'liq tayyor mashina.",
                "image_filename": "damas.png", "is_featured": True
            },
            # 6. Labo
            {
                "model": "Labo", "category": "Yuk avtomobillari", "year": 2023, 
                "price": 8900, "currency": "USD", "mileage": 12000, "transmission": "mexanika", 
                "fuel_type": "benzin", "engine_volume": 0.8, "color": "Oq", "location": "namangan",
                "description": "Chevrolet Labo bortli yuk mashinasi. Hech qanday og'ir yuk tashilmagan, faqat shaxsiy do'kon ishlari uchun foydalanilgan. Kuzov qismi toza.",
                "image_filename": "labo.png", "is_featured": False
            },
            # 7. Tracker
            {
                "model": "Tracker", "category": "Yo'ltanlamaslar", "year": 2023, 
                "price": 18900, "currency": "USD", "mileage": 14000, "transmission": "avtomat", 
                "fuel_type": "benzin", "engine_volume": 1.2, "color": "To'q kulrang", "location": "tashkent_city",
                "description": "Chevrolet Tracker Premier, eng to'liq komplektatsiya. Panorama lyuk, start-stop, zaryadlovchi panel, sensor monitor, orqa kameralar bor. Yangiday holatda.",
                "image_filename": "tracker.png", "is_featured": True
            },
            # 8. Malibu
            {
                "model": "Malibu", "category": "Yengil avtomobillar", "year": 2022, 
                "price": 29500, "currency": "USD", "mileage": 25000, "transmission": "avtomat", 
                "fuel_type": "benzin", "engine_volume": 2.0, "color": "Qora", "location": "tashkent_city",
                "description": "Malibu 2 Premier Turbo 2.0L. Qora rang. Tom panorama, charm qora salon, o'rindiqlar qizdirgichi, ventilyatsiya, memory seat, monitor. To'liq navarot qilingan.",
                "image_filename": "malibu.png", "is_featured": True
            },
            # 9. Captiva
            {
                "model": "Captiva", "category": "Yo'ltanlamaslar", "year": 2018, 
                "price": 18500, "currency": "USD", "mileage": 95000, "transmission": "avtomat", 
                "fuel_type": "benzin", "engine_volume": 3.0, "color": "Oq", "location": "fergana",
                "description": "Captiva 4 full pozitsiya. 3.0L motor. Holati ideal, kraskasi toza. Yurishi juda yumshoq. Mashina oilada asrab minilgan. Puli zarur bo'lgani uchun sotilmoqda.",
                "image_filename": "captiva.png", "is_featured": False
            },
            # 10. Onyx
            {
                "model": "Onyx", "category": "Yengil avtomobillar", "year": 2023, 
                "price": 16800, "currency": "USD", "mileage": 8000, "transmission": "avtomat", 
                "fuel_type": "benzin", "engine_volume": 1.2, "color": "Ko'k", "location": "samarkand",
                "description": "Chevrolet Onyx Premier 2. Yangi holatda, yili 2023 oxiri. Climat-control, kruiz, lyuk, monitoring blind-zone datchiklari bor. Kraskasi 100% toza.",
                "image_filename": "onyx.png", "is_featured": False
            }
        ]

        # 6. Insert Vehicles and Images
        for idx, item in enumerate(vehicles_list, 1):
            model = car_models[item["model"]]
            category = categories[item["category"]]
            
            vehicle = Vehicle.objects.create(
                brand=brand,
                model=model,
                category=category,
                year=item["year"],
                price=item["price"],
                currency=item["currency"],
                mileage=item["mileage"],
                transmission=item["transmission"],
                fuel_type=item["fuel_type"],
                engine_volume=item["engine_volume"],
                color=item["color"],
                location=item["location"],
                description=item["description"],
                is_featured=item["is_featured"],
                owner_name="Azimov Izzatillo",
                phone_number="+998 91 790 29 27"
            )
            
            # Map clean photorealistic image
            img_path = f"vehicles/{item['image_filename']}"
            
            # Create main image
            VehicleImage.objects.create(
                vehicle=vehicle,
                image=img_path,
                is_main=True
            )
            
            # Create sub image (reused for simplicity)
            VehicleImage.objects.create(
                vehicle=vehicle,
                image=img_path,
                is_main=False
            )
            
            self.stdout.write(f"GM e'lon qo'shildi ({idx}/10): {vehicle.title}")

        self.stdout.write(self.style.SUCCESS("Baza muvaffaqiyatli yangilandi! 10 ta model-aniq GM avtomobillari yuklandi."))
