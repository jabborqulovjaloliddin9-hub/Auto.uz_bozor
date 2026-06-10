from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, TemplateView, View
from django.urls import reverse_lazy, reverse
from django.contrib import messages
from django.db.models import Q, Count
from django.utils.text import slugify
from django.contrib.auth import login as auth_login
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Category, Brand, CarModel, Vehicle, VehicleImage, Inquiry
from .forms import VehicleForm, InquiryForm, CustomUserCreationForm, CustomAuthenticationForm

class SuperuserRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_superuser

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            messages.error(self.request, "Boshqaruv kabinetiga faqat Super Administrator kira oladi!")
            return redirect('app_main:home')
        messages.warning(self.request, "Boshqaruv kabinetiga kirish uchun avval tizimga kiring.")
        return super().handle_no_permission()

class HomeView(ListView):
    model = Vehicle
    template_name = 'home.html'
    context_object_name = 'vehicles'
    paginate_by = 12

    def get_queryset(self):
        queryset = Vehicle.objects.filter(is_active=True).select_related('brand', 'model', 'category').prefetch_related('images')
        
        # Search & Filtering
        q = self.request.GET.get('q', '').strip()
        if q:
            queryset = queryset.filter(
                Q(title__icontains=q) |
                Q(brand__name__icontains=q) |
                Q(model__name__icontains=q) |
                Q(description__icontains=q) |
                Q(color__icontains=q)
            )

        category_id = self.request.GET.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)

        brand_id = self.request.GET.get('brand')
        if brand_id:
            queryset = queryset.filter(brand_id=brand_id)

        model_id = self.request.GET.get('model')
        if model_id:
            queryset = queryset.filter(model_id=model_id)

        price_min = self.request.GET.get('price_min')
        if price_min:
            try:
                queryset = queryset.filter(price__gte=price_min)
            except ValueError:
                pass

        price_max = self.request.GET.get('price_max')
        if price_max:
            try:
                queryset = queryset.filter(price__lte=price_max)
            except ValueError:
                pass

        year_min = self.request.GET.get('year_min')
        if year_min:
            try:
                queryset = queryset.filter(year__gte=year_min)
            except ValueError:
                pass

        year_max = self.request.GET.get('year_max')
        if year_max:
            try:
                queryset = queryset.filter(year__lte=year_max)
            except ValueError:
                pass

        transmission = self.request.GET.get('transmission')
        if transmission:
            queryset = queryset.filter(transmission=transmission)

        fuel_type = self.request.GET.get('fuel_type')
        if fuel_type:
            queryset = queryset.filter(fuel_type=fuel_type)

        location = self.request.GET.get('location')
        if location:
            queryset = queryset.filter(location=location)

        # Sorting
        sort = self.request.GET.get('sort', 'newest')
        if sort == 'price_asc':
            queryset = queryset.order_by('price')
        elif sort == 'price_desc':
            queryset = queryset.order_by('-price')
        elif sort == 'year_desc':
            queryset = queryset.order_by('-year')
        elif sort == 'mileage_asc':
            queryset = queryset.order_by('mileage')
        else:
            queryset = queryset.order_by('-created_at')

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['brands'] = Brand.objects.all().prefetch_related('models')
        context['car_models'] = CarModel.objects.all()
        
        # Send location choices and transmission choices to templates
        context['locations'] = Vehicle.LOCATION_CHOICES
        context['transmissions'] = Vehicle.TRANSMISSION_CHOICES
        context['fuels'] = Vehicle.FUEL_CHOICES
        
        # Featured vehicles
        context['featured_vehicles'] = Vehicle.objects.filter(is_active=True, is_featured=True).prefetch_related('images')[:5]
        
        # Get count for stats
        context['total_active_count'] = Vehicle.objects.filter(is_active=True).count()
        
        # Dynamic query params for pagination preservation
        query_params = self.request.GET.copy()
        if 'page' in query_params:
            del query_params['page']
        context['query_string'] = query_params.urlencode()
        
        return context

class VehicleDetailView(DetailView):
    model = Vehicle
    template_name = 'vehicle_detail.html'
    context_object_name = 'vehicle'

    def get_queryset(self):
        return Vehicle.objects.prefetch_related('images', 'inquiries')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Related vehicles (same category, excluding this one)
        context['related_vehicles'] = Vehicle.objects.filter(
            category=self.object.category, 
            is_active=True
        ).exclude(id=self.object.id).prefetch_related('images')[:4]
        
        # Add inquiry form
        context['inquiry_form'] = InquiryForm()
        
        # Separate main image and gallery images
        images = list(self.object.images.all())
        main_img = next((x for x in images if x.is_main), None)
        if not main_img and images:
            main_img = images[0]
        context['main_image'] = main_img
        context['gallery_images'] = [x for x in images if x != main_img]
        
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        
        # Check if this is a buy/purchase modal request
        if request.POST.get('is_purchase') == 'true':
            name = request.POST.get('name', '').strip()
            phone = request.POST.get('phone_number', '').strip()
            payment = request.POST.get('payment_method', '').strip()
            msg = request.POST.get('message', '').strip()
            
            # Map payment methods
            payment_names = {
                'naqd': 'Naqd pul',
                'autocredit': 'Avtokredit (Bank)',
                'installments': 'Rassrochka (Muddatli to\'lov)'
            }
            payment_display = payment_names.get(payment, payment)
            
            # Create Inquiry with purchase marker
            full_msg = f"[XARID ARIZASI] To'lov usuli: {payment_display}."
            if msg:
                full_msg += f" Qo'shimcha shartlar: {msg}"
                
            inquiry = Inquiry.objects.create(
                vehicle=self.object,
                name=name,
                phone_number=phone,
                message=full_msg
            )
            messages.success(request, f"Xarid arizangiz yuborildi! Tez orada Azimov Izzatillo (+998 91 790 29 27) siz bilan bog'lanadi.")
            return redirect(reverse('app_main:vehicle_detail', kwargs={'pk': self.object.pk}))

        # Default fallback to regular question form
        form = InquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.vehicle = self.object
            inquiry.save()
            messages.success(request, "Arizangiz muvaffaqiyatli yuborildi! Tez orada Azimov Izzatillo siz bilan bog'lanadi.")
            return redirect(reverse('app_main:vehicle_detail', kwargs={'pk': self.object.pk}))
        else:
            context = self.get_context_data()
            context['inquiry_form'] = form
            messages.error(request, "Ma'lumotlarni to'ldirishda xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.")
            return render(request, self.template_name, context)

class VehicleCreateView(CreateView):
    model = Vehicle
    form_class = VehicleForm
    template_name = 'vehicle_create.html'

    def get_success_url(self):
        return reverse_lazy('app_main:vehicle_detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        # Save vehicle model
        self.object = form.save()
        
        # Save main image
        if 'main_image' in self.request.FILES:
            main_image_file = self.request.FILES['main_image']
            VehicleImage.objects.create(
                vehicle=self.object,
                image=main_image_file,
                is_main=True
            )
            
        # Save additional images
        if 'additional_images' in self.request.FILES:
            files = self.request.FILES.getlist('additional_images')
            for f in files[:4]:  # limit to max 4 additional images
                VehicleImage.objects.create(
                    vehicle=self.object,
                    image=f,
                    is_main=False
                )
        
        messages.success(self.request, "E'loningiz muvaffaqiyatli qo'shildi va faollashtirildi!")
        return redirect(self.get_success_url())

    def form_invalid(self, form):
        messages.error(self.request, "E'lon qo'shishda xatolik yuz berdi. Shaklni tekshirib qaytadan to'ldiring.")
        return super().form_invalid(form)

class CabinetView(SuperuserRequiredMixin, TemplateView):
    template_name = 'cabinet.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Statistics
        context['total_vehicles'] = Vehicle.objects.count()
        context['active_vehicles'] = Vehicle.objects.filter(is_active=True).count()
        context['total_inquiries'] = Inquiry.objects.count()
        context['pending_inquiries'] = Inquiry.objects.filter(is_resolved=False).count()
        
        # Lists
        context['vehicles'] = Vehicle.objects.all().select_related('brand', 'model').order_by('-created_at')
        context['inquiries'] = Inquiry.objects.all().select_related('vehicle').order_by('-created_at')
        
        return context

class ToggleInquiryStatusView(SuperuserRequiredMixin, View):
    def post(self, request, pk, *args, **kwargs):
        inquiry = get_object_or_404(Inquiry, pk=pk)
        inquiry.is_resolved = not inquiry.is_resolved
        inquiry.save()
        status_msg = "ko'rib chiqildi" if inquiry.is_resolved else "yangi holatga o'tkazildi"
        messages.success(request, f"Murojaat holati '{status_msg}' deb belgilandi.")
        return redirect(reverse('app_main:cabinet'))

class ToggleVehicleStatusView(SuperuserRequiredMixin, View):
    def post(self, request, pk, *args, **kwargs):
        vehicle = get_object_or_404(Vehicle, pk=pk)
        vehicle.is_active = not vehicle.is_active
        vehicle.save()
        status_msg = "faollashtirildi" if vehicle.is_active else "faolsizlantirildi"
        messages.success(request, f"E'lon '{vehicle.title}' muvaffaqiyatli {status_msg}.")
        return redirect(reverse('app_main:cabinet'))


class UserRegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'register.html'
    success_url = reverse_lazy('app_main:home')

    def form_valid(self, form):
        response = super().form_valid(form)
        auth_login(self.request, self.object)
        messages.success(self.request, "Muvaffaqiyatli ro'yxatdan o'tdingiz va tizimga kirdingiz!")
        return response


class UserLoginView(LoginView):
    form_class = CustomAuthenticationForm
    template_name = 'login.html'

    def get_success_url(self):
        next_url = self.request.GET.get('next')
        if next_url:
            return next_url
        if self.request.user.is_superuser:
            return reverse_lazy('app_main:cabinet')
        return reverse_lazy('app_main:home')


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('app_main:home')
