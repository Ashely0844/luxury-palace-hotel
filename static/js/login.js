document.addEventListener('DOMContentLoaded', function() {
    const passwordInput = document.getElementById('password');
    const toggleIcon = document.getElementById('toggleLoginPassword');

    if (passwordInput && toggleIcon) {
        toggleIcon.addEventListener('click', function() {
            // Toggle between password and text
            const isPassword = passwordInput.type === 'password';
            passwordInput.type = isPassword ? 'text' : 'password';

            // Toggle between Eye and Lock
            toggleIcon.textContent = isPassword ? '🔒' : '👁️';

            passwordInput.focus();
        });
    }
});