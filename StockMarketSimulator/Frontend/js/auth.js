//Email Validation
function isValidEmail(email) {
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailPattern.test(email);
}

//Register User
function register() {
    let name = document.getElementById("name").value;
    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    if(!isValidEmail(email)) {
        alert("please enter a valid email )(example@gmail.com)");
        return;
    }
    
    if (password.length < 6 ) {
        alert("Password must be at least 6 characters long");
        return; 
    }

    localStorage.setItem(email, password);
    alert("Registration successful! Please login.");
    window.location.href = "login.html";
}

function login() {
    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    if(!isValidEmail(email)) {
        alert("please enter a valid email");
        return;
    }

    const storedPassword = localStorage.getItem(email);

    if(storedPassword === password) {
        localStorage.setItem("LoggedInUser", email);
        alert("Login successful!");
        window.location.href = "dashboard.html";
    }  else {
        alert("Invalid email or password");
    }
}

function logout() {
    localStorage.clear();
    alert("You have been logged out.");
    window.location.href = "login.html";
}

function checkAuth() {
    const user = localStorage.getItem("LoggedInUser");
    if(!user) {
        alert("Please login to access this page.");
        window.location.href = "login.html";
    }
}



