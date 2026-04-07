document.addEventListener('DOMContentLoaded', function() {
    const signupForm = document.getElementById('signup-form');

    // 1. SELECT ELEMENTS
    const passwordInput = document.getElementById('password');
    const togglePassword = document.getElementById('togglePasswordSignup');

    const confirmInput = document.getElementById('confirmPassword');
    const toggleConfirm = document.getElementById('toggleConfirmPassword');

    const errorMsg = document.getElementById('password-error');

    // 2. THE TOGGLE FUNCTION (Eye to Lock)
    function enableToggle(inputField, iconBtn) {
        if (!iconBtn || !inputField) return;

        iconBtn.addEventListener('click', function() {
            // Check current type and switch
            const isPassword = inputField.type === 'password';
            inputField.type = isPassword ? 'text' : 'password';
            iconBtn.textContent = isPassword ? '🔒' : '👁️';

            // Focus back on input so user can keep typing
            inputField.focus();
        });
    }

    // Activate the buttons for both fields
    enableToggle(passwordInput, togglePassword);
    enableToggle(confirmInput, toggleConfirm);

    // 3. REAL-TIME MATCH CHECK (Optional but helpful)
    // This removes the red error message as soon as the user starts fixing it
    [passwordInput, confirmInput].forEach(input => {
        input.addEventListener('input', () => {
            errorMsg.textContent = "";
        });
    });

    // 4. FINAL VALIDATION ON SUBMIT
    signupForm.addEventListener('submit', function(e) {
        const pass = passwordInput.value;
        const confirmPass = confirmInput.value;

        // Regex: 8+ chars, 1 letter, 1 number, 1 special char (# or @)
        const regex = /^(?=.*[A-Za-z])(?=.*\d)(?=.*[@#])[A-Za-z\d@#]{8,}$/;

        if (!regex.test(pass)) {
            e.preventDefault();
            errorMsg.textContent = "⚠️ Security Error: Use 8+ chars with a letter, number, and # or @.";
            passwordInput.focus();
        }
        else if (pass !== confirmPass) {
            e.preventDefault();
            errorMsg.textContent = "❌ Passwords do not match!";
            confirmInput.focus();
        } else {
            // If everything is okay
            console.log("Form is valid. Submitting to Flask...");
        }
    });
});