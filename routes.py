from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import login_user, logout_user, login_required, current_user
from models import User
from extensions import db
from utils import generate_otp, send_otp_email, get_ip_location, extract_face, verify_face
import json

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return redirect(url_for('main.login'))

@main.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        face_image = request.form.get('face_image') # base64
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists.')
            return redirect(url_for('main.register'))
            
        if User.query.filter_by(email=email).first():
            flash('Email already exists.')
            return redirect(url_for('main.register'))
            
        # Process face
        face_img = extract_face(face_image)
        if face_img is None:
            flash('Could not detect a face. Please try again.')
            return redirect(url_for('main.register'))
            
        # Get IP and Location
        ip_addr = request.remote_addr
        location = get_ip_location(ip_addr)
        
        user = User(username=username, email=email, registered_ip=ip_addr, registered_location=location)
        user.set_password(password)
        user.face_encoding = json.dumps(face_img.tolist())
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful. Please login.')
        return redirect(url_for('main.login'))
        
    return render_template('register.html')

@main.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        if user is None or not user.check_password(password):
            flash('Invalid username or password')
            return redirect(url_for('main.login'))
            
        # Step 1 passed, proceed to OTP
        session['login_user_id'] = user.id
        otp = generate_otp()
        session['login_otp'] = otp
        
        send_otp_email(user.email, otp)
        flash(f'TEST MODE - Your OTP is: {otp}', 'info')
        
        return redirect(url_for('main.verify_otp'))
        
    return render_template('login.html')

@main.route('/verify_otp', methods=['GET', 'POST'])
def verify_otp():
    if 'login_user_id' not in session:
        return redirect(url_for('main.login'))
        
    if request.method == 'POST':
        otp_input = request.form.get('otp')
        if otp_input == session.get('login_otp'):
            return redirect(url_for('main.verify_face_route'))
        else:
            flash('Invalid OTP.')
            
    return render_template('verify_otp.html')

@main.route('/verify_face', methods=['GET', 'POST'])
def verify_face_route():
    if 'login_user_id' not in session:
        return redirect(url_for('main.login'))
        
    if request.method == 'POST':
        face_image = request.form.get('face_image')
        user = User.query.get(session['login_user_id'])
        
        new_face = extract_face(face_image)
        if new_face is None:
            return {'success': False, 'message': 'No face detected.'}
            
        if verify_face(user.face_encoding, new_face):
            # Face verified, now check IP/Location
            ip_addr = request.remote_addr
            current_location = get_ip_location(ip_addr)
            
            # Simple check: same country/city (very basic)
            # In a real app, calculate distance or just notify if different country
            if current_location != user.registered_location and current_location != "Localhost":
                # For demo purposes, we still let them in but could flag it
                flash(f'Warning: Login from unrecognized location ({current_location}). Registered: {user.registered_location}')
            
            # All factors passed!
            login_user(user)
            session.pop('login_user_id', None)
            session.pop('login_otp', None)
            return {'success': True, 'redirect': url_for('main.dashboard')}
        else:
            return {'success': False, 'message': 'Face verification failed.'}
            
    return render_template('verify_face.html')

@main.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@main.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.login'))
