// Initialize everything on DOM load
document.addEventListener('DOMContentLoaded', function() {
    wrapFormElements();
    addHeaderSection();
    initInteractiveElements();
    initFormValidation();
    initBMICalculator();
    addDecoElements();
    addNavLinks();
});

// Wrap form elements in grid layouts
function wrapFormElements() {
    const fieldsets = document.querySelectorAll('fieldset');
    
    fieldsets.forEach((fieldset, index) => {
        const labels = Array.from(fieldset.querySelectorAll('label'));
        
        // Separate checkbox labels from input labels
        const checkboxLabels = labels.filter(label => 
            label.querySelector('input[type="checkbox"]')
        );
        const inputLabels = labels.filter(label => 
            !label.querySelector('input[type="checkbox"]') && 
            (label.querySelector('input[type="number"]') || label.querySelector('select'))
        );
        
        // Handle input fields
        if (inputLabels.length > 0) {
            const grid = document.createElement('div');
            grid.className = 'form-grid';
            
            inputLabels.forEach(label => {
                const wrapper = document.createElement('div');
                wrapper.className = 'input-wrapper';
                wrapper.appendChild(label.cloneNode(true));
                grid.appendChild(wrapper);
                label.remove();
            });
            
            fieldset.insertBefore(grid, fieldset.querySelector('legend').nextSibling);
        }
        
        // Handle checkboxes
        if (checkboxLabels.length > 0) {
            const checkboxGrid = document.createElement('div');
            checkboxGrid.className = 'checkbox-grid';
            
            checkboxLabels.forEach(label => {
                checkboxGrid.appendChild(label);
            });
            
            fieldset.appendChild(checkboxGrid);
        }
    });
}

// Add header section to container
function addHeaderSection() {
    const container = document.querySelector('.container');
    const h1 = container.querySelector('h1');
    const firstP = container.querySelector('p');
    
    if (h1 && !h1.closest('.header-section')) {
        const headerSection = document.createElement('div');
        headerSection.className = 'header-section';
        
        container.insertBefore(headerSection, container.firstChild);
        headerSection.appendChild(h1);
        if (firstP) headerSection.appendChild(firstP);
    }
}

// Interactive elements
function initInteractiveElements() {
    // Animate fieldsets on scroll
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.animation = 'slideUp 0.6s ease-out forwards';
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.2 });

    document.querySelectorAll('fieldset').forEach(fieldset => {
        fieldset.style.opacity = '0';
        fieldset.style.transform = 'translateY(30px)';
        observer.observe(fieldset);
    });

    // Add slide up animation
    if (!document.querySelector('#slideUpAnimation')) {
        const style = document.createElement('style');
        style.id = 'slideUpAnimation';
        style.textContent = `
            @keyframes slideUp {
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }
        `;
        document.head.appendChild(style);
    }

    // Interactive input effects
    const inputs = document.querySelectorAll('input[type="number"], select');
    inputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.parentElement.style.transform = 'scale(1.02)';
        });
        
        input.addEventListener('blur', function() {
            this.parentElement.style.transform = 'scale(1)';
        });
    });

    // Checkbox animations
    const checkboxes = document.querySelectorAll('input[type="checkbox"]');
    checkboxes.forEach(checkbox => {
        checkbox.addEventListener('change', function() {
            const label = this.closest('label');
            if (this.checked) {
                label.style.animation = 'checkBounce 0.4s ease';
            }
        });
    });

    if (!document.querySelector('#checkBounceAnimation')) {
        const style = document.createElement('style');
        style.id = 'checkBounceAnimation';
        style.textContent = `
            @keyframes checkBounce {
                0%, 100% { transform: scale(1) translateX(0); }
                50% { transform: scale(1.05) translateX(5px); }
            }
        `;
        document.head.appendChild(style);
    }
}

// Form validation
function initFormValidation() {
    const form = document.querySelector('form');
    if (!form) return;

    const inputs = form.querySelectorAll('input[type="number"]');
    
    inputs.forEach(input => {
        input.addEventListener('input', function() {
            validateField(this);
        });
    });

    form.addEventListener('submit', function(e) {
        let isValid = true;
        
        inputs.forEach(input => {
            if (!validateField(input)) {
                isValid = false;
            }
        });

        if (!isValid) {
            e.preventDefault();
            showToast('Please fill all required fields correctly', 'error');
            return;
        }

        // Show loading state
        const btn = form.querySelector('button[type="submit"]');
        if (btn) {
            btn.classList.add('loading');
            btn.innerHTML = '<span class="spinner"></span> Processing your plan...';
            btn.disabled = true;
        }
    });
}

function validateField(input) {
    const value = parseFloat(input.value);
    const min = parseFloat(input.getAttribute('min'));
    const max = parseFloat(input.getAttribute('max'));
    const required = input.hasAttribute('required');
    
    let isValid = true;
    
    if (required && !input.value) {
        isValid = false;
    } else if (min !== null && !isNaN(min) && value < min) {
        isValid = false;
    } else if (max !== null && !isNaN(max) && value > max) {
        isValid = false;
    }
    
    if (input.value) {
        if (isValid) {
            input.style.borderColor = '#4ECDC4';
            input.style.background = 'rgba(78, 205, 196, 0.05)';
        } else {
            input.style.borderColor = '#F38181';
            input.style.background = 'rgba(243, 129, 129, 0.05)';
        }
    } else {
        input.style.borderColor = '#e8ecef';
        input.style.background = '#fafbfc';
    }
    
    return isValid;
}

// BMI Calculator
function initBMICalculator() {
    const weightInput = document.querySelector('input[name="weight"]');
    const heightInput = document.querySelector('input[name="height"]');
    
    if (!weightInput || !heightInput) return;

    const bmiCard = document.createElement('div');
    bmiCard.style.cssText = `
        margin-top: 20px;
        padding: 20px;
        background: linear-gradient(135deg, #FFE66D 0%, #FFD93D 100%);
        border-radius: 15px;
        text-align: center;
        font-weight: 600;
        color: #2D3142;
        display: none;
        animation: slideDown 0.3s ease;
        box-shadow: 0 4px 15px rgba(255, 230, 109, 0.3);
    `;
    
    const wrapper = weightInput.closest('.input-wrapper').parentElement;
    wrapper.appendChild(bmiCard);

    const calculateBMI = () => {
        const weight = parseFloat(weightInput.value);
        const height = parseFloat(heightInput.value) / 100;
        
        if (weight && height && height > 0) {
            const bmi = (weight / (height * height)).toFixed(1);
            let category, color, emoji;
            
            if (bmi < 18.5) {
                category = 'Underweight';
                color = '#4ECDC4';
                emoji = '📉';
            } else if (bmi < 25) {
                category = 'Normal Weight';
                color = '#95E1D3';
                emoji = '✅';
            } else if (bmi < 30) {
                category = 'Overweight';
                color = '#FFE66D';
                emoji = '⚠️';
            } else {
                category = 'Obese';
                color = '#F38181';
                emoji = '🔴';
            }
            
            bmiCard.innerHTML = `${emoji} Your BMI: <strong>${bmi}</strong> (${category})`;
            bmiCard.style.background = `linear-gradient(135deg, ${color}, ${color}dd)`;
            bmiCard.style.display = 'block';
        } else {
            bmiCard.style.display = 'none';
        }
    };

    weightInput.addEventListener('input', calculateBMI);
    heightInput.addEventListener('input', calculateBMI);
}

// Toast notifications
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 20px 30px;
        border-radius: 15px;
        font-weight: 600;
        z-index: 9999;
        box-shadow: 0 8px 20px rgba(0,0,0,0.15);
        animation: slideInRight 0.4s ease, slideOutRight 0.4s ease 2.6s;
        max-width: 400px;
    `;
    
    if (type === 'error') {
        toast.style.background = 'linear-gradient(135deg, #F38181, #ff9999)';
        toast.style.color = 'white';
        toast.innerHTML = `❌ ${message}`;
    } else if (type === 'success') {
        toast.style.background = 'linear-gradient(135deg, #95E1D3, #a8e6cf)';
        toast.style.color = '#2D3142';
        toast.innerHTML = `✅ ${message}`;
    } else {
        toast.style.background = 'linear-gradient(135deg, #4ECDC4, #6fd9d1)';
        toast.style.color = 'white';
        toast.innerHTML = `ℹ️ ${message}`;
    }
    
    document.body.appendChild(toast);
    
    setTimeout(() => toast.remove(), 3000);
}

// Add toast animations
if (!document.querySelector('#toastAnimations')) {
    const style = document.createElement('style');
    style.id = 'toastAnimations';
    style.textContent = `
        @keyframes slideInRight {
            from {
                transform: translateX(400px);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }
        @keyframes slideOutRight {
            from {
                transform: translateX(0);
                opacity: 1;
            }
            to {
                transform: translateX(400px);
                opacity: 0;
            }
        }
        @keyframes slideDown {
            from {
                transform: translateY(-20px);
                opacity: 0;
            }
            to {
                transform: translateY(0);
                opacity: 1;
            }
        }
    `;
    document.head.appendChild(style);
}

// Add decorative elements
function addDecoElements() {
    if (!document.querySelector('.decorative-circle')) {
        const circle1 = document.createElement('div');
        circle1.className = 'decorative-circle circle-1';
        
        const circle2 = document.createElement('div');
        circle2.className = 'decorative-circle circle-2';
        
        document.body.appendChild(circle1);
        document.body.appendChild(circle2);
    }
}

// Wrap navigation links
function addNavLinks() {
    const container = document.querySelector('.container');
    const links = container.querySelectorAll('a');
    
    if (links.length > 0 && !document.querySelector('.nav-links')) {
        const navSection = document.createElement('div');
        navSection.className = 'nav-links';
        
        links.forEach(link => {
            navSection.appendChild(link);
        });
        
        container.appendChild(navSection);
    }
}

// Add smooth scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
});

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        const form = document.querySelector('form');
        if (form) form.requestSubmit();
    }
});

// Add required asterisks
document.querySelectorAll('input[required], select[required]').forEach(input => {
    const label = input.closest('label');
    if (label && !label.querySelector('.required-mark')) {
        const asterisk = document.createElement('span');
        asterisk.className = 'required-mark';
        asterisk.textContent = ' *';
        asterisk.style.color = '#FF6B6B';
        asterisk.style.fontWeight = 'bold';
        label.insertBefore(asterisk, label.firstChild);
    }
});