from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout
from django.db.models import Q
import re
from base.models import Profile
from base.utils import template_pass
import random
import re
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail

def login(request):
    if request.method == "POST":
        username_or_email = request.POST.get("username").strip()
        password = request.POST.get("password").strip()

        
        if not username_or_email or not password:
            messages.error(request, "Please enter both username/email and password.")
            return render(request, "base/login.html")

        try:
            # Fetch user by username OR email
            user_obj = User.objects.get(Q(username=username_or_email) | Q(email=username_or_email))
            username = user_obj.username
        except User.DoesNotExist:
            username = None

        if username:
            user = authenticate(request, username=username, password=password)
        else:
            user = None

        print(user)
        if user is not None:
            if user.is_superuser:
                auth_login(request, user)
                messages.success(request, f"Welcome back, {user.first_name}!")
                return redirect("admin_dashboard")

            # For non-admins, require email verification
            profile = getattr(user, "profile", None)
            if not profile or not profile.email_verified:
                messages.warning(request, "Please verify your email before logging in.")
                return redirect("verify_email")

            # Verified normal user — proceed
            auth_login(request, user)
            messages.success(request, f"Welcome back, {user.first_name}!")
            return redirect("landing") 
        else:
            messages.error(request, "Invalid credentials. Please try again.")

    context = {}
    return render(request, template_pass("base", "login"), context)


def register(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email", "").strip()
        mobile_no = request.POST.get("mobile_no")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        errors = []
        context = {}

        # Password match check
        if password != confirm_password:
            errors.append("Passwords do not match.")

        if len(username) != 10 or not username.isdigit():
            errors.append("Incorrect Username. It should be a comuter number (e.g., 2021000001)")

                
        pattern = r"^[^@]+@([a-zA-Z0-9-]+\.)*unza\.zm$"

        if not re.fullmatch(pattern, email, flags=re.IGNORECASE):
            errors.append("Email must be a valid UNZA email (e.g., user@unza.zm, user@cs.unza.zm)")

        # Username exists
        if User.objects.filter(username=username).exists():
            errors.append("Username already taken.")

        # Email exists
        if User.objects.filter(email=email).exists():
            errors.append("Email is already registered.")


        if errors:
            context["errors"] = errors
            # Keep entered values except password
            context.update(
                {
                    "first_name": first_name,
                    "last_name": last_name,
                    "username": username,
                    "email": email,
                    "mobile_no": mobile_no,
                }
            )
            return render(request, template_pass("base", "register"), context)

        # Create the user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password, 
            first_name=first_name,
            last_name=last_name,
        )
        
        code = f"{random.randint(100000, 999999)}"


        profile = Profile.objects.create(
            user=user,
            mobile_number=mobile_no,
            verification_code=code
        )
        profile.save()
        
        # Send email
        send_mail(
            subject="Verify Your Email – FINDII Lost & Found Portal",
            message=(
                f"Dear {first_name},\n\n"
                "Thank you for registering on the FINDII Lost & Found platform.\n\n"
                f"Your 6-digit email verification code is: **{code}**\n\n"
                "Please enter this code on the verification page to activate your account.\n\n"
                "If you did not create an account, please ignore this email.\n\n"
                "Kind regards,\n"
                "The FINDII Lost & Found Team\n"
                "University of Zambia\n"
                "Email: support@unza.zm"
            ),
            from_email="FINDIT Lost & Found",  # looks more official
            recipient_list=[email],
            fail_silently=False,
        )


        messages.success(
            request, "Your account has been created successfully! Please log in."
        )
        messages.info(request, "A verification code has been sent to your email.")
        request.session["pending_user"] = user.id  # store temporarily for verification
        return redirect("verify_email")

    context = {}
    return render(request, template_pass("base", "register"), context)


def verify_email(request):
    user_id = request.session.get("pending_user")
    user = get_object_or_404(User, id=user_id)
    profile = user.profile

    if request.method == "POST":
        entered_code = request.POST.get("verification_code")

        if entered_code == profile.verification_code:
            profile.email_verified = True
            profile.verification_code = None
            profile.save()
            messages.success(request, "Your email has been verified successfully!")
            return redirect("login")
        else:
            messages.error(request, "Invalid verification code. Please try again.")

    return render(request, template_pass("base", "verify_email"), {"email": user.email})


def logout_view(request):
    logout(request)
    storage = messages.get_messages(request)
    for _ in storage:
        pass

    messages.info(request, "You have been logged out successfully.")
    return redirect("login")
