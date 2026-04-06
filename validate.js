/**
 * ============================================================
 *  validate.js  —  Sub Task 3: JavaScript Form Validation
 *  Student Feedback Registration Form
 * ============================================================
 *
 *  Validation Rules:
 *  1. Student Name:        must not be empty
 *  2. Email ID:            must match proper email format
 *  3. Mobile Number:       must contain valid digits only (10 digits)
 *  4. Gender:              at least one option must be selected
 *  5. Department:          must be selected (not blank)
 *  6. Feedback Comments:   must not be blank & minimum 10 words
 * ============================================================
 */

'use strict';

/* ── DOM References ── */
const form       = document.getElementById('feedback-form');
const nameInput  = document.getElementById('student-name');
const emailInput = document.getElementById('email-id');
const mobileInput= document.getElementById('mobile-number');
const deptSelect = document.getElementById('department');
const feedbackTA = document.getElementById('feedback-comments');
const genderGrp  = document.getElementById('gender-group');
const progressFill = document.getElementById('progress-fill');
const successBanner= document.getElementById('success-banner');
const wordCountEl  = document.getElementById('word-count');

/* ── Regex Patterns ── */
const EMAIL_REGEX  = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const MOBILE_REGEX = /^[6-9]\d{9}$/;          // Indian 10-digit mobile number
const DIGITS_ONLY  = /^\d+$/;

/* ─────────────────────────────────────────────────────
   Helper: show / clear error messages
───────────────────────────────────────────────────── */
function showError(inputEl, errorId, message) {
  const errEl = document.getElementById(errorId);
  if (!errEl) return;
  errEl.innerHTML = `⚠️ ${message}`;
  errEl.classList.add('show');
  if (inputEl) inputEl.classList.replace('valid', 'invalid') || inputEl.classList.add('invalid');
}

function clearError(inputEl, errorId) {
  const errEl = document.getElementById(errorId);
  if (!errEl) return;
  errEl.innerHTML = '';
  errEl.classList.remove('show');
  if (inputEl) {
    inputEl.classList.remove('invalid');
    inputEl.classList.add('valid');
  }
}

/* ─────────────────────────────────────────────────────
   Individual Validators
───────────────────────────────────────────────────── */

/** 1. Validate Student Name */
function validateName() {
  const val = nameInput.value.trim();
  if (val === '') {
    showError(nameInput, 'name-error', 'Student name should not be empty.');
    return false;
  }
  if (val.length < 2) {
    showError(nameInput, 'name-error', 'Name must be at least 2 characters.');
    return false;
  }
  clearError(nameInput, 'name-error');
  return true;
}

/** 2. Validate Email ID */
function validateEmail() {
  const val = emailInput.value.trim();
  if (val === '') {
    showError(emailInput, 'email-error', 'Email should not be empty.');
    return false;
  }
  if (!EMAIL_REGEX.test(val)) {
    showError(emailInput, 'email-error', 'Enter a valid email format (e.g. user@domain.com).');
    return false;
  }
  clearError(emailInput, 'email-error');
  return true;
}

/** 3. Validate Mobile Number */
function validateMobile() {
  const val = mobileInput.value.trim();
  if (val === '') {
    showError(mobileInput, 'mobile-error', 'Mobile number should not be empty.');
    return false;
  }
  if (!DIGITS_ONLY.test(val)) {
    showError(mobileInput, 'mobile-error', 'Mobile number must contain digits only.');
    return false;
  }
  if (!MOBILE_REGEX.test(val)) {
    showError(mobileInput, 'mobile-error', 'Enter a valid 10-digit mobile number (starts with 6–9).');
    return false;
  }
  clearError(mobileInput, 'mobile-error');
  return true;
}

/** 4. Validate Gender Selection */
function validateGender() {
  const selected = document.querySelector('input[name="gender"]:checked');
  if (!selected) {
    showError(null, 'gender-error', 'Please select at least one gender option.');
    genderGrp.classList.add('invalid-group');
    return false;
  }
  clearError(null, 'gender-error');
  genderGrp.classList.remove('invalid-group');
  return true;
}

/** 5. Validate Department */
function validateDepartment() {
  if (!deptSelect.value || deptSelect.value === '') {
    showError(deptSelect, 'dept-error', 'Please select your department.');
    return false;
  }
  clearError(deptSelect, 'dept-error');
  return true;
}

/** 6. Validate Feedback Comments */
function validateFeedback() {
  const val   = feedbackTA.value.trim();
  const words = val === '' ? [] : val.split(/\s+/).filter(w => w.length > 0);
  if (val === '') {
    showError(feedbackTA, 'feedback-error', 'Feedback comments should not be blank.');
    return false;
  }
  if (words.length < 10) {
    showError(feedbackTA, 'feedback-error', `Feedback must be at least 10 words (currently ${words.length} word${words.length === 1 ? '' : 's'}).`);
    return false;
  }
  clearError(feedbackTA, 'feedback-error');
  return true;
}

/* ─────────────────────────────────────────────────────
   Progress Bar: count filled fields → update bar
───────────────────────────────────────────────────── */
function updateProgress() {
  let filled = 0;
  const total = 6;
  if (nameInput.value.trim())   filled++;
  if (emailInput.value.trim())  filled++;
  if (mobileInput.value.trim()) filled++;
  if (deptSelect.value)         filled++;
  if (document.querySelector('input[name="gender"]:checked')) filled++;
  if (feedbackTA.value.trim())  filled++;
  progressFill.style.width = `${Math.round((filled / total) * 100)}%`;
}

/* ─────────────────────────────────────────────────────
   Live Word Count for Feedback Textarea
───────────────────────────────────────────────────── */
feedbackTA.addEventListener('input', function () {
  const words = this.value.trim().split(/\s+/).filter(w => w.length > 0);
  const count = this.value.trim() === '' ? 0 : words.length;
  wordCountEl.textContent = count;
  wordCountEl.className   = count >= 10 ? 'word-count-num met' : 'word-count-num';
  updateProgress();
});

/* ─────────────────────────────────────────────────────
   Live Ripple on Submit Button
───────────────────────────────────────────────────── */
document.getElementById('submit-btn').addEventListener('click', function (e) {
  const circle = document.createElement('span');
  const rect   = this.getBoundingClientRect();
  circle.style.left = `${e.clientX - rect.left - 30}px`;
  circle.style.top  = `${e.clientY - rect.top  - 30}px`;
  circle.classList.add('ripple-circle');
  this.appendChild(circle);
  setTimeout(() => circle.remove(), 600);
});

/* ─────────────────────────────────────────────────────
   Real-time Validation on Blur (field loses focus)
───────────────────────────────────────────────────── */
nameInput  .addEventListener('blur', validateName);
emailInput .addEventListener('blur', validateEmail);
mobileInput.addEventListener('blur', validateMobile);
deptSelect .addEventListener('blur', validateDepartment);
feedbackTA .addEventListener('blur', validateFeedback);
document.querySelectorAll('input[name="gender"]')
         .forEach(r => r.addEventListener('change', validateGender));

/* ─────────────────────────────────────────────────────
   Update progress on any input change
───────────────────────────────────────────────────── */
[nameInput, emailInput, mobileInput, deptSelect].forEach(el => {
  el.addEventListener('input', updateProgress);
});
document.querySelectorAll('input[name="gender"]')
         .forEach(r => r.addEventListener('change', updateProgress));

/* ─────────────────────────────────────────────────────
   Form Submit Handler
───────────────────────────────────────────────────── */
form.addEventListener('submit', function (e) {
  e.preventDefault();   // prevent actual page reload
  successBanner.style.display = 'none';

  // Run all validators — collect results
  const results = [
    validateName(),
    validateEmail(),
    validateMobile(),
    validateDepartment(),
    validateGender(),
    validateFeedback()
  ];

  const allValid = results.every(Boolean);

  if (allValid) {
    // Show success banner
    successBanner.style.display = 'flex';
    successBanner.scrollIntoView({ behavior: 'smooth', block: 'center' });

    // In a real app you'd POST to server here;
    // for demo, log collected data to console:
    console.log('✅ Form submitted successfully:', {
      studentName:       nameInput.value.trim(),
      emailId:           emailInput.value.trim(),
      mobileNumber:      mobileInput.value.trim(),
      department:        deptSelect.value,
      gender:            document.querySelector('input[name="gender"]:checked')?.value,
      feedbackComments:  feedbackTA.value.trim()
    });
  } else {
    // Scroll to first error
    const firstError = form.querySelector('.error-msg.show');
    firstError?.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }
});

/* ─────────────────────────────────────────────────────
   Reset Handler — clear visual states
───────────────────────────────────────────────────── */
form.addEventListener('reset', function () {
  setTimeout(() => {
    // Clear all error states
    document.querySelectorAll('.error-msg').forEach(el => {
      el.classList.remove('show');
      el.innerHTML = '';
    });
    document.querySelectorAll('input, select, textarea').forEach(el => {
      el.classList.remove('valid', 'invalid');
    });
    genderGrp.classList.remove('invalid-group');
    successBanner.style.display = 'none';
    wordCountEl.textContent = '0';
    wordCountEl.className   = 'word-count-num';
    progressFill.style.width = '0%';
  }, 0);
});
