document.addEventListener("DOMContentLoaded", function () {
    const formTitle = document.getElementById("form-title");
    const authForm = document.getElementById("auth-form");
    const toggleForm = document.getElementById("toggle-form");

    let isLogin = true;

    toggleForm.addEventListener("click", function (e) {
        e.preventDefault();

        isLogin = !isLogin;
        formTitle.textContent = isLogin ? "Login" : "Sign Up";
        authForm.innerHTML = isLogin ? loginForm() : signupForm();

        authForm.classList.add("fade-in");
        setTimeout(() => authForm.classList.remove("fade-in"), 500);
    });

    function loginForm() {
        return `
            <div class="input-group">
                <input type="email" id="email" required>
                <label>Email</label>
            </div>
            <div class="input-group">
                <input type="password" id="password" required>
                <label>Password</label>
            </div>
            <div class="extra-options">
                <a href="#">Forgot Password?</a>
            </div>
            <button type="submit" class="btn">Login</button>
            <p class="toggle-text">Don't have an account? <a href="#" id="toggle-form">Sign up</a></p>
        `;
    }

    function signupForm() {
        return `
            <div class="input-group">
                <input type="text" id="name" required>
                <label>Full Name</label>
            </div>
            <div class="input-group">
                <input type="email" id="email" required>
                <label>Email</label>
            </div>
            <div class="input-group">
                <input type="password" id="password" required>
                <label>Password</label>
            </div>
            <button type="submit" class="btn">Sign Up</button>
            <p class="toggle-text">Already have an account? <a href="#" id="toggle-form">Login</a></p>
        `;
    }
});
function checkPassword() {
    let password = document.getElementById("password").value;
    let message = document.getElementById("password-message");

    // Regex to check if password contains at least one uppercase letter
    let uppercaseRegex = /[A-Z]/;

    if (password.length < 8) {
        message.innerText = "Password must be at least 8 characters long.";
        message.style.color = "red";
    } else if (!uppercaseRegex.test(password)) {
        message.innerText = "Password must contain at least one uppercase letter.";
        message.style.color = "red";
    } else {
        message.innerText = "Password is valid.";
        message.style.color = "green";
    }
}

function validateForm() {
    let password = document.getElementById("password").value;
    let confirmPassword = document.getElementById("password_confirm").value;
    let message = document.getElementById("confirm-password-message");

    if (password !== confirmPassword) {
        message.innerText = "Passwords do not match.";
        message.style.color = "red";
        return false; // Prevent form submission
    }
    
    return true; // Allow form submission
}
