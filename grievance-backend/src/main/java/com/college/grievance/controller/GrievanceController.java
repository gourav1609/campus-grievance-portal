package com.college.grievance.controller;

import com.college.grievance.model.Grievance;
import com.college.grievance.repository.GrievanceRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.mail.SimpleMailMessage;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Random;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class GrievanceController {

    @Autowired
    private GrievanceRepository grievanceRepository;

    @Autowired(required = false)
    private JavaMailSender mailSender;

    private final Map<String, String> otpStorage = new HashMap<>();

    @PostMapping("/login")
    public Map<String, String> login(@RequestBody Map<String, String> credentials) {
        String email = credentials.get("email");
        String password = credentials.get("password");

        Map<String, String> response = new HashMap<>();
        if ("admin@campus.com".equals(email) && "admin123".equals(password)) {
            response.put("role", "admin");
            response.put("message", "Admin login successful");
            return response;
        }
        response.put("role", "error");
        response.put("message", "Invalid credentials");
        return response;
    }

    @PostMapping("/send-otp")
    public Map<String, String> sendOtp(@RequestBody Map<String, String> request) {
        String recipient = request.get("email");
        
        Map<String, String> response = new HashMap<>();
        if (recipient == null || recipient.trim().isEmpty()) {
            response.put("status", "error");
            response.put("message", "Please enter a valid email or mobile number");
            return response;
        }

        String otp = String.format("%04d", new Random().nextInt(10000));
        otpStorage.put(recipient, otp);

        String whatsappUrl = "";
        boolean emailSent = false;

        if (recipient.contains("@") && mailSender != null) {
            try {
                SimpleMailMessage message = new SimpleMailMessage();
                message.setTo(recipient);
                message.setSubject("Campus Grievance Portal - Login OTP");
                message.setText("Dear Student,\n\nYour verification OTP code is: " + otp + "\n\nRegards,\nCampus Grievance Portal");
                mailSender.send(message);
                emailSent = true;
                System.out.println("📧 [GMAIL SENT] OTP sent to: " + recipient);
            } catch (Exception e) {
                System.out.println("⚠️ Gmail Error: " + e.getMessage());
                System.out.println("📧 [FALLBACK OTP] Code for " + recipient + " is: " + otp);
            }
        } else {
            String messageText = "Hello! Your Campus Grievance Portal OTP is: " + otp;
            whatsappUrl = "https://api.whatsapp.com/send?phone=91" + recipient.replaceAll("[^0-9]", "") + "&text=" + java.net.URLEncoder.encode(messageText, java.nio.charset.StandardCharsets.UTF_8);
            System.out.println("🟢 [WHATSAPP OTP] Code for " + recipient + " is: " + otp);
        }

        response.put("status", "success");
        response.put("message", "OTP generated successfully!");
        response.put("whatsappUrl", whatsappUrl);
        response.put("emailSent", String.valueOf(emailSent));
        if (!emailSent) {
            response.put("fallbackOtp", otp);
        }
        return response;
    }

    @PostMapping("/verify-otp")
    public Map<String, String> verifyOtp(@RequestBody Map<String, String> request) {
        String recipient = request.get("email");
        String enteredOtp = request.get("otp");

        Map<String, String> response = new HashMap<>();
        String storedOtp = otpStorage.get(recipient);
        if (storedOtp != null && storedOtp.equals(enteredOtp)) {
            otpStorage.remove(recipient);
            response.put("role", "student");
            response.put("message", "OTP verified successfully");
            return response;
        }

        response.put("role", "error");
        response.put("message", "Invalid or expired OTP");
        return response;
    }

    @PostMapping("/grievances")
    public Grievance submitGrievance(@RequestBody Grievance grievance) {
        return grievanceRepository.save(grievance);
    }

    @GetMapping("/grievances")
    public List<Grievance> getAllGrievances() {
        return grievanceRepository.findAll();
    }

    @PutMapping("/grievances/{id}/status")
    public Grievance updateStatus(@PathVariable Long id, @RequestBody Map<String, String> statusMap) {
        Grievance grievance = grievanceRepository.findById(id).orElseThrow();
        grievance.setStatus(statusMap.get("status"));
        return grievanceRepository.save(grievance);
    }
    @DeleteMapping("/grievances/{id}")
    public Map<String, String> deleteGrievance(@PathVariable Long id) {
        Map<String, String> response = new HashMap<>();
        try {
            grievanceRepository.deleteById(id);
            response.put("status", "success");
            response.put("message", "Grievance deleted successfully");
        } catch (Exception e) {
            response.put("status", "error");
            response.put("message", "Failed to delete grievance");
        }
        return response;
    }
}