import os
import shutil
from django.urls import path
from django.core.management import call_command
from django.conf import settings
from . import views

# Programmatic auto-initialization for zero-terminal setups
def auto_initialize():
    # 1. Run migrations programmatically
    try:
        call_command('makemigrations', 'app_main', interactive=False)
        call_command('migrate', interactive=False)
    except Exception as e:
        print("Auto migration warning:", e)

    # 2. Seed/update database programmatically on load
    try:
        call_command('seed_data')
    except Exception as e:
        print("Auto seeding warning:", e)

    # 3. Synchronize generated hero image to static directory
    try:
        src = r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\hero_car_natural_1781113072598.png"
        
        # Copy to staticfiles/images/
        dst_dir = os.path.join(settings.BASE_DIR, 'staticfiles', 'images')
        os.makedirs(dst_dir, exist_ok=True)
        dst = os.path.join(dst_dir, 'hero_bg.png')
        if os.path.exists(src):
            shutil.copy(src, dst)
            
        # Copy to static/images/
        static_dst_dir = os.path.join(settings.BASE_DIR, 'static', 'images')
        os.makedirs(static_dst_dir, exist_ok=True)
        static_dst = os.path.join(static_dst_dir, 'hero_bg.png')
        if os.path.exists(src):
            shutil.copy(src, static_dst)

        # Copy photorealistic seed car images to media/vehicles/
        media_src_dst = [
            (r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\gm_cobalt_1781114685954.png", "cobalt.png"),
            (r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\gm_gentra_1781114702820.png", "gentra.png"),
            (r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\gm_spark_1781114718816.png", "spark.png"),
            (r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\gm_nexia3_1781114738336.png", "nexia3.png"),
            (r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\gm_damas_1781114753071.png", "damas.png"),
            (r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\gm_labo_1781114767197.png", "labo.png"),
            (r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\seed_byd_crossover_real_1781114464305.png", "tracker.png"),
            (r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\seed_luxury_sedan_1781113972151.png", "malibu.png"),
            (r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\seed_hyundai_suv_real_1781114450168.png", "captiva.png"),
            (r"C:\Users\nolvo\.gemini\antigravity-ide\brain\d14aad01-976e-4da6-924f-2d09113c7ba2\seed_chevrolet_sedan_real_1781114434266.png", "onyx.png"),
        ]
        media_vehicles_dir = os.path.join(settings.BASE_DIR, 'media', 'vehicles')
        os.makedirs(media_vehicles_dir, exist_ok=True)
        
        for src_path, filename in media_src_dst:
            dst_path = os.path.join(media_vehicles_dir, filename)
            if os.path.exists(src_path):
                shutil.copy(src_path, dst_path)

        # Cleanup redundant files in media/vehicles/ to free up space
        allowed_files = {
            "cobalt.png", "gentra.png", "spark.png", "nexia3.png", "damas.png",
            "labo.png", "tracker.png", "malibu.png", "captiva.png", "onyx.png"
        }
        for f in os.listdir(media_vehicles_dir):
            if f not in allowed_files:
                try:
                    os.remove(os.path.join(media_vehicles_dir, f))
                except Exception as e:
                    print("Error removing redundant media file:", f, e)
    except Exception as e:
        print("Auto image copy warning:", e)

# Run initialization
auto_initialize()

app_name = 'app_main'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('vehicle/<int:pk>/', views.VehicleDetailView.as_view(), name='vehicle_detail'),
    path('vehicle/add/', views.VehicleCreateView.as_view(), name='vehicle_create'),
    path('cabinet/', views.CabinetView.as_view(), name='cabinet'),
    path('cabinet/inquiry/<int:pk>/toggle/', views.ToggleInquiryStatusView.as_view(), name='toggle_inquiry'),
    path('cabinet/vehicle/<int:pk>/toggle/', views.ToggleVehicleStatusView.as_view(), name='toggle_vehicle'),
    path('register/', views.UserRegisterView.as_view(), name='register'),
    path('login/', views.UserLoginView.as_view(), name='login'),
    path('logout/', views.UserLogoutView.as_view(), name='logout'),
]

