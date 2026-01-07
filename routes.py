from flask import Blueprint, render_template, redirect, url_for, request
from flask_login import login_user, logout_user, login_required, current_user
from models import User, Project
from extensions import db

main = Blueprint('main', __name__)

# ---------------- LOGIN ----------------
@main.route('/', methods=['GET', 'POST'])
@main.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(email=request.form['email']).first()
        if user and user.check_password(request.form['password']):
            login_user(user)
            return redirect(url_for('main.dashboard'))
    return render_template('login.html')


# ---------------- DASHBOARD ----------------
@main.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'admin':
        projects = Project.query.all()
        return render_template('admin_dashboard.html', projects=projects)
    else:
        projects = Project.query.filter_by(client_id=current_user.id).all()
        return render_template('client_dashboard.html', projects=projects)


# ---------------- CREATE PROJECT (ADMIN) ----------------
@main.route('/create-project', methods=['POST'])
@login_required
def create_project():
    if current_user.role != 'admin':
        return redirect(url_for('main.dashboard'))

    project = Project(
        name=request.form['name'],
        description=request.form['description'],
        status=request.form['status'],
        client_id=request.form['client_id']
    )

    db.session.add(project)
    db.session.commit()

    return redirect(url_for('main.dashboard'))


# ---------------- PROJECT DETAIL ----------------
@main.route('/project/<int:project_id>')
@login_required
def project_detail(project_id):
    project = Project.query.get_or_404(project_id)
    return render_template('project_detail.html', project=project)


# ---------------- LOGOUT ----------------
@main.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.login'))
