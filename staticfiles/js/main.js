document.addEventListener('DOMContentLoaded', () => {
    
    // -------------------------------------------------------------
    // 1. Theme Management (Dark/Light Mode)
    // -------------------------------------------------------------
    const themeToggleBtn = document.getElementById('themeToggleBtn');
    const themeIcon = themeToggleBtn ? themeToggleBtn.querySelector('i') : null;
    
    const setTheme = (theme) => {
        document.documentElement.setAttribute('data-theme', theme);
        localStorage.setItem('theme', theme);
        
        if (themeIcon) {
            if (theme == 'light') {
                themeIcon.className = 'fas fa-moon';
            } else {
                themeIcon.className = 'fas fa-sun';
            }
        }
    };
    
    // Init theme
    const savedTheme = localStorage.getItem('theme') || 'dark';
    setTheme(savedTheme);
    
    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', () => {
            const currentTheme = document.documentElement.getAttribute('data-theme') || 'dark';
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            setTheme(newTheme);
        });
    }

    // -------------------------------------------------------------
    // 2. Auto-hide Django Messages/Toasts
    // -------------------------------------------------------------
    const alerts = document.querySelectorAll('.msg-alert');
    alerts.forEach(alert => {
        // Auto-close after 5 seconds
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transform = 'translateX(100%)';
            alert.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            setTimeout(() => {
                alert.remove();
            }, 500);
        }, 5000);
        
        // Close button click
        const closeBtn = alert.querySelector('.msg-close-btn');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => {
                alert.remove();
            });
        }
    });

    // -------------------------------------------------------------
    // 3. Detail Page - Photo Gallery Swapper
    // -------------------------------------------------------------
    const mainGalleryImg = document.getElementById('mainGalleryImg');
    const thumbItems = document.querySelectorAll('.thumb-item');
    
    if (mainGalleryImg && thumbItems.length > 0) {
        thumbItems.forEach(thumb => {
            thumb.addEventListener('click', () => {
                // Remove active class from all
                thumbItems.forEach(t => t.classList.remove('active'));
                
                // Add active to current
                thumb.classList.add('active');
                
                // Swap image with transition
                const targetSrc = thumb.dataset.src;
                mainGalleryImg.style.opacity = '0.3';
                mainGalleryImg.style.transition = 'opacity 0.2s ease';
                
                setTimeout(() => {
                    mainGalleryImg.src = targetSrc;
                    mainGalleryImg.style.opacity = '1';
                }, 200);
            });
        });
    }

    // -------------------------------------------------------------
    // 4. Dynamic Brand -> Model Cascading Select
    // -------------------------------------------------------------
    const brandSelect = document.getElementById('id_brand');
    const modelSelect = document.getElementById('id_model');
    
    if (brandSelect && modelSelect) {
        // Save initial models list to data attributes
        const allModels = Array.from(modelSelect.options).map(opt => ({
            value: opt.value,
            text: opt.text,
            brandId: opt.dataset.brand || ''
        }));
        
        const filterModels = () => {
            const selectedBrandId = brandSelect.value;
            
            // Clear current options
            modelSelect.innerHTML = '';
            
            // Add initial empty/prompt option
            const promptOpt = document.createElement('option');
            promptOpt.value = '';
            promptOpt.text = 'Modelni tanlang...';
            modelSelect.appendChild(promptOpt);
            
            // Filter and append
            allModels.forEach(model => {
                if (!selectedBrandId || model.brandId == selectedBrandId || model.value == '') {
                    // Avoid appending empty models
                    if(model.value != '') {
                        const opt = document.createElement('option');
                        opt.value = model.value;
                        opt.text = model.text;
                        opt.dataset.brand = model.brandId;
                        modelSelect.appendChild(opt);
                    }
                }
            });
        };
        
        // Run once on load and attach listener
        brandSelect.addEventListener('change', filterModels);
        // If brand is pre-selected, run filter
        if (brandSelect.value) {
            filterModels();
        }
    }

    // -------------------------------------------------------------
    // 5. Add Listing Page - Multi-step Form Coordinator
    // -------------------------------------------------------------
    const stepPanels = document.querySelectorAll('.form-step-panel');
    const stepTrackItems = document.querySelectorAll('.step-track-item');
    const btnNext1 = document.getElementById('btnNext1');
    const btnNext2 = document.getElementById('btnNext2');
    const btnPrev2 = document.getElementById('btnPrev2');
    const btnPrev3 = document.getElementById('btnPrev3');
    
    const goToStep = (stepNumber) => {
        // stepNumber is 1-indexed (1, 2, 3)
        stepPanels.forEach((panel, idx) => {
            if (idx + 1 === stepNumber) {
                panel.classList.add('active');
            } else {
                panel.classList.remove('active');
            }
        });
        
        stepTrackItems.forEach((track, idx) => {
            track.classList.remove('active', 'completed');
            if (idx + 1 === stepNumber) {
                track.classList.add('active');
            } else if (idx + 1 < stepNumber) {
                track.classList.add('completed');
            }
        });
    };
    
    // Check validation for Step 1
    const validateStep1 = () => {
        const category = document.getElementById('id_category');
        const brand = document.getElementById('id_brand');
        const model = document.getElementById('id_model');
        const year = document.querySelector('input[name="year"]');
        
        if (!category.value || !brand.value || !model.value || !year.value) {
            alert("Iltimos, avtomobil turi, brend, model va ishlab chiqarilgan yilini to'ldiring!");
            return false;
        }
        return true;
    };
    
    // Check validation for Step 2
    const validateStep2 = () => {
        const price = document.querySelector('input[name="price"]');
        const mileage = document.querySelector('input[name="mileage"]');
        
        if (!price.value || !mileage.value) {
            alert("Iltimos, narxi va yurgan masofasini (km) kiriting!");
            return false;
        }
        return true;
    };
    
    if (stepPanels.length > 0) {
        if (btnNext1) {
            btnNext1.addEventListener('click', (e) => {
                e.preventDefault();
                if (validateStep1()) {
                    goToStep(2);
                }
            });
        }
        
        if (btnNext2) {
            btnNext2.addEventListener('click', (e) => {
                e.preventDefault();
                if (validateStep2()) {
                    goToStep(3);
                }
            });
        }
        
        if (btnPrev2) {
            btnPrev2.addEventListener('click', (e) => {
                e.preventDefault();
                goToStep(1);
            });
        }
        
        if (btnPrev3) {
            btnPrev3.addEventListener('click', (e) => {
                e.preventDefault();
                goToStep(2);
            });
        }
    }

    // -------------------------------------------------------------
    // 6. Image Uploads Preview Grids
    // -------------------------------------------------------------
    const mainImageInput = document.getElementById('main_image_input');
    const mainImagePreviewGrid = document.getElementById('main_image_preview_grid');
    const additionalImagesInput = document.getElementById('additional_images_input');
    const additionalImagesPreviewGrid = document.getElementById('additional_images_preview_grid');
    
    // Helper to generate preview card
    const createPreviewCard = (file) => {
        const card = document.createElement('div');
        card.className = 'preview-thumb-card';
        
        const img = document.createElement('img');
        img.src = URL.createObjectURL(file);
        card.appendChild(img);
        
        return card;
    };
    
    if (mainImageInput && mainImagePreviewGrid) {
        mainImageInput.addEventListener('change', () => {
            mainImagePreviewGrid.innerHTML = '';
            if (mainImageInput.files && mainImageInput.files[0]) {
                const card = createPreviewCard(mainImageInput.files[0]);
                mainImagePreviewGrid.appendChild(card);
            }
        });
    }
    
    if (additionalImagesInput && additionalImagesPreviewGrid) {
        additionalImagesInput.addEventListener('change', () => {
            additionalImagesPreviewGrid.innerHTML = '';
            const files = Array.from(additionalImagesInput.files).slice(0, 4); // limit to 4
            files.forEach(file => {
                const card = createPreviewCard(file);
                additionalImagesPreviewGrid.appendChild(card);
            });
        });
    }

    // -------------------------------------------------------------
    // 7. Cabinet Dashboard Tab Switcher
    // -------------------------------------------------------------
    const tabBtns = document.querySelectorAll('.cabinet-tab-btn');
    const tabContents = document.querySelectorAll('.cabinet-tab-content');
    
    if (tabBtns.length > 0 && tabContents.length > 0) {
        tabBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                const targetTab = btn.dataset.tab;
                
                // Remove active classes
                tabBtns.forEach(b => b.classList.remove('active'));
                tabContents.forEach(c => c.classList.remove('active'));
                
                // Add active to current
                btn.classList.add('active');
                const contentPanel = document.getElementById(`${targetTab}Tab`);
                if (contentPanel) {
                    contentPanel.classList.add('active');
                }
            });
        });
    }

    // -------------------------------------------------------------
    // 8. Purchase Modal Toggler
    // -------------------------------------------------------------
    const btnBuyNow = document.getElementById('btnBuyNow');
    const purchaseModal = document.getElementById('purchaseModal');
    const closePurchaseModal = document.getElementById('closePurchaseModal');
    
    if (btnBuyNow && purchaseModal) {
        btnBuyNow.addEventListener('click', () => {
            purchaseModal.classList.add('active');
        });
        
        if (closePurchaseModal) {
            closePurchaseModal.addEventListener('click', () => {
                purchaseModal.classList.remove('active');
            });
        }
        
        // Close on clicking backdrop
        purchaseModal.addEventListener('click', (e) => {
            if (e.target === purchaseModal) {
                purchaseModal.classList.remove('active');
            }
        });
    }
});
