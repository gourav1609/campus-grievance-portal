let pendingEmail = "";

document.getElementById('loginForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    const email = document.getElementById('email').value; // यहाँ मोबाइल नंबर आ रहा है
    const password = document.getElementById('password').value;

    // Check if Admin Login
    if (email === "admin@campus.com") {
        try {
            const response = await fetch(`${API_BASE_URL}/api/login`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email, password })
            });
            const data = await response.json();
            if (data.role === 'admin') {
                localStorage.setItem('userEmail', email);
                window.location.href = 'admin-dashboard.html';
                return;
            }
        } catch (err) {
            console.error(err);
        }
        alert('Invalid Admin credentials');
        return;
    }

    // Student Login: Request OTP flow
    if (!pendingEmail) {
        try {
            const response = await fetch(`${API_BASE_URL}/api/send-otp`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email })
            });
            const data = await response.json();
            
            if (data.status === 'success') {
                pendingEmail = email;
                
                // 🟢 WhatsApp Integration: Automatically open WhatsApp chat with pre-filled OTP message!
                if (data.whatsappUrl) {
                    window.open(data.whatsappUrl, '_blank');
                }

                if (data.emailSent === 'true') {
                    alert('OTP sent to your email! Please check your inbox (or Spam folder).');
                } else if (data.fallbackOtp) {
                    alert('OTP generated: ' + data.fallbackOtp + ' (Direct email/SMS delivery is unavailable on free hosting, so OTP is shown here for login.)');
                } else {
                    alert('OTP generated! Check your WhatsApp window or server logs.');
                }
                
                // Change password field to OTP input field
                document.getElementById('password').placeholder = "Enter 4-digit OTP";
                document.getElementById('password').type = "text";
                document.querySelector('.btn').innerText = "Verify OTP & Login";
            } else {
                alert('Server message: ' + data.message);
            }
        } catch (err) {
            console.error(err);
            alert('Connection failed! Backend server may be starting up or unreachable. Please try again in a few seconds.');
        }
    } else {
        // Verify OTP
        const otp = document.getElementById('password').value;
        try {
            const response = await fetch(`${API_BASE_URL}/api/verify-otp`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email: pendingEmail, otp })
            });
            const data = await response.json();

            if (data.role === 'student') {
                localStorage.setItem('userEmail', pendingEmail);
                window.location.href = 'student-dashboard.html';
            } else {
                alert('Invalid OTP. Please try again.');
            }
        } catch (err) {
            alert('Error verifying OTP.');
        }
    }
});